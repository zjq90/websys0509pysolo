import itertools
import random
from collections import Counter
import numpy as np

class MandelCondensationAlgorithm:
    def __init__(self):
        self.red_balls_range = list(range(1, 34))
        self.blue_balls_range = list(range(1, 17))
        self.fibonacci_weights = self._generate_fibonacci_weights(33)
        
    def _generate_fibonacci_weights(self, n):
        fib = [1, 1]
        for i in range(2, n):
            fib.append(fib[i-1] + fib[i-2])
        max_fib = max(fib)
        return [f / max_fib for f in fib]
    
    def analyze_frequency(self, history_data):
        red_frequency = Counter()
        blue_frequency = Counter()
        
        for record in history_data:
            red_balls = [record['red1'], record['red2'], record['red3'], 
                        record['red4'], record['red5'], record['red6']]
            red_frequency.update(red_balls)
            blue_frequency[record['blue']] += 1
        
        return red_frequency, blue_frequency
    
    def generate_candidate_pool(self, history_data, pool_size=20):
        red_frequency, blue_frequency = self.analyze_frequency(history_data)
        
        red_with_score = []
        for num in self.red_balls_range:
            freq_score = red_frequency.get(num, 0)
            fib_score = self.fibonacci_weights[num - 1]
            combined_score = freq_score * 0.7 + fib_score * 0.3
            red_with_score.append((num, combined_score))
        
        red_with_score.sort(key=lambda x: x[1], reverse=True)
        selected_reds = [num for num, score in red_with_score[:pool_size]]
        
        blue_with_score = []
        for num in self.blue_balls_range:
            freq_score = blue_frequency.get(num, 0)
            fib_score = self.fibonacci_weights[num - 1]
            combined_score = freq_score * 0.6 + fib_score * 0.4
            blue_with_score.append((num, combined_score))
        
        blue_with_score.sort(key=lambda x: x[1], reverse=True)
        selected_blues = [num for num, score in blue_with_score[:8]]
        
        return selected_reds, selected_blues
    
    def _condensation_filter(self, combination, history_data):
        sorted_combo = sorted(combination)
        
        odd_count = sum(1 for num in sorted_combo if num % 2 == 1)
        if odd_count < 2 or odd_count > 4:
            return False
        
        low_count = sum(1 for num in sorted_combo if num <= 16)
        mid_count = sum(1 for num in sorted_combo if 17 <= num <= 25)
        high_count = sum(1 for num in sorted_combo if num >= 26)
        
        if low_count < 1 or mid_count < 1 or high_count < 1:
            return False
        
        sum_total = sum(sorted_combo)
        if sum_total < 70 or sum_total > 140:
            return False
        
        consecutive_count = 0
        for i in range(len(sorted_combo) - 1):
            if sorted_combo[i + 1] - sorted_combo[i] == 1:
                consecutive_count += 1
        if consecutive_count > 2:
            return False
        
        return True
    
    def generate_compressed_combinations(self, selected_reds, compression_level='light'):
        if compression_level == 'light':
            target_count = 10000
            n_fixed = 4
        else:
            target_count = 3000
            n_fixed = 5
        
        all_combinations = list(itertools.combinations(selected_reds, 6))
        
        filtered_combinations = []
        for combo in all_combinations:
            if self._condensation_filter(combo, []):
                filtered_combinations.append(combo)
        
        if len(filtered_combinations) > target_count:
            filtered_combinations = random.sample(filtered_combinations, target_count)
        
        return filtered_combinations
    
    def condense_combinations_mandel(self, combinations, fixed_count=5):
        if len(combinations) == 0:
            return []
        
        all_numbers = [num for combo in combinations for num in combo]
        number_counter = Counter(all_numbers)
        
        top_numbers = [num for num, count in number_counter.most_common(fixed_count)]
        
        condensed = []
        for combo in combinations:
            match_count = sum(1 for num in top_numbers if num in combo)
            if match_count >= fixed_count - 1:
                condensed.append(combo)
        
        return condensed
    
    def generate_final_predictions(self, compressed_combinations, selected_blues, num_predictions=5):
        if not compressed_combinations:
            return []
        
        predictions = []
        for _ in range(min(num_predictions, len(compressed_combinations))):
            red_combo = list(random.choice(compressed_combinations))
            red_combo.sort()
            blue = random.choice(selected_blues)
            predictions.append({
                'red_balls': red_combo,
                'blue_ball': blue
            })
        
        return predictions
    
    def full_prediction_pipeline(self, history_data, compression_level='light', num_predictions=5):
        selected_reds, selected_blues = self.generate_candidate_pool(history_data)
        compressed_combinations = self.generate_compressed_combinations(selected_reds, compression_level)
        
        fixed_count = 4 if compression_level == 'light' else 5
        condensed_combinations = self.condense_combinations_mandel(compressed_combinations, fixed_count)
        
        if not condensed_combinations:
            condensed_combinations = compressed_combinations
        
        predictions = self.generate_final_predictions(condensed_combinations, selected_blues, num_predictions)
        
        return {
            'predictions': predictions,
            'candidate_reds': selected_reds,
            'candidate_blues': selected_blues,
            'combination_count': len(condensed_combinations),
            'compression_level': compression_level
        }
    
    def check_hits(self, prediction, actual_draw):
        pred_red = set(prediction['red_balls'])
        pred_blue = prediction['blue_ball']
        
        actual_red = set([actual_draw['red1'], actual_draw['red2'], actual_draw['red3'],
                         actual_draw['red4'], actual_draw['red5'], actual_draw['red6']])
        actual_blue = actual_draw['blue']
        
        hit_red = list(pred_red & actual_red)
        hit_blue = 1 if pred_blue == actual_blue else 0
        
        return {
            'hit_red_count': len(hit_red),
            'hit_blue': hit_blue,
            'hit_red': sorted(hit_red)
        }
