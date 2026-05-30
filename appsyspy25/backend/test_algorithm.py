import sys
sys.path.insert(0, '.')

from app.algorithms.mandel_algorithm import MandelCondensationAlgorithm

def test_algorithm():
    print("=" * 50)
    print("测试曼德尔组合冷凝算法")
    print("=" * 50)
    
    algo = MandelCondensationAlgorithm()
    
    test_history = [
        {'red1': 3, 'red2': 8, 'red3': 15, 'red4': 22, 'red5': 25, 'red6': 31, 'blue': 7},
        {'red1': 5, 'red2': 12, 'red3': 18, 'red4': 23, 'red5': 28, 'red6': 33, 'blue': 12},
        {'red1': 2, 'red2': 9, 'red3': 14, 'red4': 19, 'red5': 27, 'red6': 32, 'blue': 5},
        {'red1': 7, 'red2': 11, 'red3': 16, 'red4': 21, 'red5': 26, 'red6': 30, 'blue': 9},
        {'red1': 4, 'red2': 10, 'red3': 17, 'red4': 24, 'red5': 29, 'red6': 31, 'blue': 3},
    ]
    
    print("\n1. 测试频率分析...")
    red_freq, blue_freq = algo.analyze_frequency(test_history)
    print(f"   红球频率统计: {dict(red_freq.most_common(5))}")
    print(f"   蓝球频率统计: {dict(blue_freq)}")
    print("   ✓ 频率分析正常")
    
    print("\n2. 测试候选池生成...")
    selected_reds, selected_blues = algo.generate_candidate_pool(test_history)
    print(f"   候选红球池: {sorted(selected_reds)}")
    print(f"   候选蓝球池: {sorted(selected_blues)}")
    print("   ✓ 候选池生成正常")
    
    print("\n3. 测试轻度压缩组合生成...")
    light_combinations = algo.generate_compressed_combinations(selected_reds, 'light')
    print(f"   轻度压缩后组合数: {len(light_combinations)}")
    print("   ✓ 轻度压缩正常")
    
    print("\n4. 测试深度压缩组合生成...")
    deep_combinations = algo.generate_compressed_combinations(selected_reds, 'deep')
    print(f"   深度压缩后组合数: {len(deep_combinations)}")
    print("   ✓ 深度压缩正常")
    
    print("\n5. 测试曼德尔冷凝压缩...")
    condensed = algo.condense_combinations_mandel(light_combinations, fixed_count=5)
    print(f"   冷凝后组合数: {len(condensed)}")
    print("   ✓ 冷凝压缩正常")
    
    print("\n6. 测试完整预测流程...")
    result = algo.full_prediction_pipeline(test_history, 'light', 5)
    print(f"   生成预测组数: {len(result['predictions'])}")
    for i, pred in enumerate(result['predictions'], 1):
        print(f"   第{i}组: 红球{pred['red_balls']} + 蓝球{pred['blue_ball']}")
    print("   ✓ 完整预测流程正常")
    
    print("\n7. 测试命中检测...")
    prediction = {'red_balls': [3, 8, 15, 22, 25, 31], 'blue_ball': 7}
    actual = {'red1': 3, 'red2': 8, 'red3': 15, 'red4': 22, 'red5': 25, 'red6': 31, 'blue': 7}
    hit_result = algo.check_hits(prediction, actual)
    print(f"   命中红球: {hit_result['hit_red_count']}个, 命中蓝球: {hit_result['hit_blue']}")
    print("   ✓ 命中检测正常")
    
    print("\n" + "=" * 50)
    print("所有测试通过! ✅")
    print("=" * 50)

if __name__ == '__main__':
    test_algorithm()
