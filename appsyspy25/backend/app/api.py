from flask import Blueprint, request, jsonify, current_app
from app.services.lottery_service import LotteryService
import csv
import io
from flask import make_response

api_bp = Blueprint('api', __name__)

def get_lottery_service():
    return LotteryService(current_app.config['DATABASE_PATH'])

@api_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'message': '双色球预测API服务运行正常'})

@api_bp.route('/predict/generate', methods=['POST'])
def generate_predictions():
    try:
        data = request.get_json() or {}
        compression_level = data.get('compression_level', 'light')
        num_predictions = min(int(data.get('num_predictions', 5)), 10)
        
        service = get_lottery_service()
        result = service.generate_predictions(
            compression_level=compression_level,
            num_predictions=num_predictions
        )
        
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/history', methods=['GET'])
def get_history():
    try:
        limit = int(request.args.get('limit', 50))
        service = get_lottery_service()
        data = service.get_history_data(limit=limit)
        
        return jsonify({
            'success': True,
            'data': data
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/history/import', methods=['POST'])
def import_history():
    try:
        data = request.get_json()
        service = get_lottery_service()
        result = service.import_draw_data(data)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/history/update', methods=['POST'])
def update_history():
    try:
        service = get_lottery_service()
        result = service.update_latest_draws()
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/predictions', methods=['GET'])
def get_predictions():
    try:
        page = int(request.args.get('page', 1))
        page_size = int(request.args.get('page_size', 20))
        
        service = get_lottery_service()
        result = service.get_prediction_records(page=page, page_size=page_size)
        
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/predictions/<int:prediction_id>/check', methods=['POST'])
def check_prediction(prediction_id):
    try:
        service = get_lottery_service()
        result = service.check_prediction_hits(prediction_id)
        
        if result is None:
            return jsonify({'success': False, 'message': '预测记录不存在'}), 404
        
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/statistics', methods=['GET'])
def get_statistics():
    try:
        service = get_lottery_service()
        result = service.get_statistics()
        
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/combinations/export', methods=['POST'])
def export_combinations():
    try:
        data = request.get_json() or {}
        compression_level = data.get('compression_level', 'light')
        
        service = get_lottery_service()
        history_data = service.get_history_data(limit=50)
        
        from app.algorithms.mandel_algorithm import MandelCondensationAlgorithm
        algo = MandelCondensationAlgorithm()
        selected_reds, selected_blues = algo.generate_candidate_pool(history_data)
        combinations = algo.generate_compressed_combinations(selected_reds, compression_level)
        
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(['序号', '红球1', '红球2', '红球3', '红球4', '红球5', '红球6'])
        
        for idx, combo in enumerate(combinations, 1):
            writer.writerow([idx] + list(combo))
        
        response = make_response(output.getvalue())
        response.headers['Content-Type'] = 'text/csv; charset=utf-8'
        response.headers['Content-Disposition'] = f'attachment; filename=combinations_{compression_level}.csv'
        
        return response
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@api_bp.route('/info/mandel', methods=['GET'])
def get_mandel_info():
    info = {
        'story': '''
        斯蒂芬·曼德尔（Stefan Mandel）是一位罗马尼亚数学家，他在20世纪60年代开发了一种彩票算法。
        曼德尔的核心思想是：通过数学方法，将彩票的所有可能组合进行"冷凝"压缩，
        只保留那些概率较高的组合，从而大幅降低购买成本。
        
        他最著名的成就是在1992年，通过组织团队购买了弗吉尼亚州彩票
        700万种组合中的550万种，成功中得头奖2700万美元。
        
        然而，需要明确的是：
        1. 现代彩票规则已经改变，这种方法已不再适用
        2. 彩票本质是随机概率事件，没有任何算法可以保证中奖
        3. 本应用仅为娱乐和算法演示用途
        ''',
        'algorithm_principle': '''
        组合冷凝算法原理：
        1. 从历史数据中提取高频号码，生成候选池
        2. 基于奇偶比、区间分布、和值等条件过滤组合
        3. 锁定高频号码作为"固定号"，仅保留少量变量
        4. 将原1772万种组合压缩至数千种
        ''',
        'probability_note': '''
        双色球中奖概率：
        - 一等奖（6+1）：1/17721088
        - 二等奖（6+0）：1/1181406
        - 三等奖（5+1）：1/109389
        - 四等奖（5+0或4+1）：1/2302
        - 五等奖（4+0或3+1）：1/129
        - 六等奖（2+1或1+1或0+1）：1/17
        
        请理性购彩，量力而行！
        '''
    }
    
    return jsonify({
        'success': True,
        'data': info
    })
