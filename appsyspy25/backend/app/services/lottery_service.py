import json
from datetime import datetime
from app.models.database import get_db
from app.algorithms.mandel_algorithm import MandelCondensationAlgorithm
import requests

class LotteryService:
    def __init__(self, db_path):
        self.db_path = db_path
        self.algorithm = MandelCondensationAlgorithm()
    
    def get_history_data(self, limit=100):
        conn = get_db(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM history_draws 
            ORDER BY issue_number DESC 
            LIMIT ?
        ''', (limit,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def generate_predictions(self, compression_level='light', num_predictions=5):
        history_data = self.get_history_data(limit=50)
        result = self.algorithm.full_prediction_pipeline(
            history_data, 
            compression_level=compression_level,
            num_predictions=num_predictions
        )
        
        prediction_time = datetime.now().isoformat()
        conn = get_db(self.db_path)
        cursor = conn.cursor()
        
        prediction_ids = []
        for pred in result['predictions']:
            red_balls_str = ','.join(map(str, pred['red_balls']))
            cursor.execute('''
                INSERT INTO predictions 
                (prediction_time, red_balls, blue_ball, compression_level)
                VALUES (?, ?, ?, ?)
            ''', (prediction_time, red_balls_str, pred['blue_ball'], compression_level))
            prediction_ids.append(cursor.lastrowid)
        
        conn.commit()
        conn.close()
        
        return {
            'predictions': result['predictions'],
            'prediction_time': prediction_time,
            'combination_count': result['combination_count'],
            'compression_level': compression_level,
            'prediction_ids': prediction_ids
        }
    
    def get_prediction_records(self, page=1, page_size=20):
        conn = get_db(self.db_path)
        cursor = conn.cursor()
        
        offset = (page - 1) * page_size
        cursor.execute('''
            SELECT p.*, pr.hit_red_count, pr.hit_blue, pr.hit_red, pr.checked
            FROM predictions p
            LEFT JOIN prediction_records pr ON p.id = pr.prediction_id
            ORDER BY p.prediction_time DESC
            LIMIT ? OFFSET ?
        ''', (page_size, offset))
        
        rows = cursor.fetchall()
        cursor.execute('SELECT COUNT(*) as count FROM predictions')
        total = cursor.fetchone()['count']
        
        conn.close()
        
        records = []
        for row in rows:
            record = dict(row)
            record['red_balls'] = list(map(int, record['red_balls'].split(',')))
            if record['hit_red']:
                record['hit_red'] = list(map(int, record['hit_red'].split(','))) if record['hit_red'] else []
            records.append(record)
        
        return {
            'records': records,
            'total': total,
            'page': page,
            'page_size': page_size
        }
    
    def check_prediction_hits(self, prediction_id):
        conn = get_db(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM predictions WHERE id = ?', (prediction_id,))
        prediction = cursor.fetchone()
        
        if not prediction:
            conn.close()
            return None
        
        pred = dict(prediction)
        pred_red_balls = list(map(int, pred['red_balls'].split(',')))
        
        cursor.execute('''
            SELECT * FROM history_draws 
            ORDER BY issue_number DESC 
            LIMIT 10
        ''')
        recent_draws = cursor.fetchall()
        
        best_hit = None
        for draw in recent_draws:
            draw_dict = dict(draw)
            actual_red = set([draw_dict['red1'], draw_dict['red2'], draw_dict['red3'],
                            draw_dict['red4'], draw_dict['red5'], draw_dict['red6']])
            actual_blue = draw_dict['blue']
            
            hit_red = list(set(pred_red_balls) & actual_red)
            hit_blue = 1 if pred['blue_ball'] == actual_blue else 0
            
            if best_hit is None or len(hit_red) > best_hit['hit_red_count']:
                best_hit = {
                    'hit_red_count': len(hit_red),
                    'hit_blue': hit_blue,
                    'hit_red': sorted(hit_red),
                    'issue_number': draw_dict['issue_number'],
                    'draw_date': draw_dict['draw_date']
                }
        
        if best_hit:
            hit_red_str = ','.join(map(str, best_hit['hit_red'])) if best_hit['hit_red'] else ''
            cursor.execute('''
                INSERT OR REPLACE INTO prediction_records 
                (prediction_id, hit_red_count, hit_blue, hit_red, checked)
                VALUES (?, ?, ?, ?, 1)
            ''', (prediction_id, best_hit['hit_red_count'], best_hit['hit_blue'], hit_red_str))
            conn.commit()
        
        conn.close()
        return best_hit
    
    def import_draw_data(self, draw_data):
        conn = get_db(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO history_draws 
                (issue_number, draw_date, red1, red2, red3, red4, red5, red6, blue)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                draw_data['issue_number'],
                draw_data['draw_date'],
                draw_data['red1'],
                draw_data['red2'],
                draw_data['red3'],
                draw_data['red4'],
                draw_data['red5'],
                draw_data['red6'],
                draw_data['blue']
            ))
            conn.commit()
            success = True
            message = '导入成功'
        except Exception as e:
            success = False
            message = f'导入失败: {str(e)}'
        
        conn.close()
        return {'success': success, 'message': message}
    
    def update_latest_draws(self):
        try:
            url = 'http://www.cwl.gov.cn/cwl_admin/front/cwlkj/search/kjxx/findDrawNotice'
            params = {'name': 'ssq', 'issueCount': '30'}
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, params=params, headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('state') == 0:
                    result_list = data.get('result', [])
                    imported_count = 0
                    
                    for item in result_list:
                        draw_data = {
                            'issue_number': item['code'],
                            'draw_date': item['date'].split(' ')[0],
                        }
                        
                        red_balls = list(map(int, item['red'].split(',')))
                        for i in range(6):
                            draw_data[f'red{i+1}'] = red_balls[i]
                        draw_data['blue'] = int(item['blue'])
                        
                        result = self.import_draw_data(draw_data)
                        if result['success']:
                            imported_count += 1
                    
                    return {'success': True, 'count': imported_count, 'message': f'成功更新{imported_count}条数据'}
            
            return {'success': False, 'message': '获取数据失败，使用模拟数据更新'}
        except Exception as e:
            return {'success': False, 'message': f'更新失败: {str(e)}'}
    
    def get_statistics(self):
        history_data = self.get_history_data(limit=100)
        red_freq, blue_freq = self.algorithm.analyze_frequency(history_data)
        
        return {
            'red_frequency': dict(red_freq),
            'blue_frequency': dict(blue_freq),
            'total_draws': len(history_data)
        }
