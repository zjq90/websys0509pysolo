
<template>
  <view class="container">
    <view class="card" v-if="!hasApplied">
      <view class="section-title">学位申请</view>
      
      <view class="form-item">
        <text class="label required">学位类型</text>
        <picker :value="degreeIndex" :range="degreeTypes" @change="onDegreeChange">
          <view class="picker-value">
            {{ degreeTypes[degreeIndex] || '请选择' }}
          </view>
        </picker>
      </view>

      <view class="form-item">
        <text class="label required">申请学位</text>
        <picker :value="degreeIndex" :range="degreeNames" @change="onDegreeNameChange">
          <view class="picker-value">
            {{ degreeNames[degreeNameIndex] || '请选择' }}
          </view>
        </picker>
      </view>

      <view class="form-item">
        <text class="label required">研究方向</text>
        <textarea 
          v-model="researchDirection" 
          placeholder="请输入研究方向"
          maxlength="200"
        />
      </view>

      <view class="form-item">
        <text class="label required">导师姓名</text>
        <input v-model="supervisorName" placeholder="请输入导师姓名" type="text" />
      </view>

      <view class="form-item">
        <text class="label">备注说明</text>
        <textarea 
          v-model="remarks" 
          placeholder="请输入备注说明（选填）"
          maxlength="500"
        />
      </view>

      <button class="submit-btn" @click="submitApplication">
        提交申请
      </button>
    </view>

    <view v-else class="card">
      <view class="application-status">
        <view class="status-icon">✅</view>
        <text class="status-title">学位申请已提交</text>
        <text class="status-desc">您的申请正在审核中，请耐心等待</text>
      </view>

      <view class="application-info">
        <view class="info-item">
          <text class="info-label">申请编号</text>
          <text class="info-value">DEG20240115001</text>
        </view>
        <view class="info-item">
          <text class="info-label">申请时间</text>
          <text class="info-value">2024-01-15 10:30:00</text>
        </view>
        <view class="info-item">
          <text class="info-label">学位类型</text>
          <text class="info-value">学术学位</text>
        </view>
        <view class="info-item">
          <text class="info-label">申请学位</text>
          <text class="info-value">工学硕士</text>
        </view>
        <view class="info-item">
          <text class="info-label">审核状态</text>
          <view class="status-badge reviewing">学院审核中</view>
        </view>
      </view>

      <view class="progress-steps">
        <view 
          v-for="(step, index) in steps" 
          :key="index"
          :class="['step-item', { active: index <= currentStep, done: index < currentStep }]"
        >
          <view class="step-dot"></view>
          <text class="step-label">{{ step }}</text>
        </view>
      </view>
    </view>

    <view class="section-title">申请条件</view>
    <view class="card">
      <view class="condition-item" v-for="(condition, index) in conditions" :key="index">
        <view :class="['condition-icon', condition.met ? 'met' : 'not-met']">
          {{ condition.met ? '✓' : '○' }}
        </view>
        <view class="condition-content">
          <text class="condition-title">{{ condition.title }}</text>
          <text class="condition-desc">{{ condition.desc }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const hasApplied = ref(true)
const degreeIndex = ref(0)
const degreeNameIndex = ref(0)
const researchDirection = ref('')
const supervisorName = ref('')
const remarks = ref('')
const currentStep = ref(1)

const degreeTypes = ['学术学位', '专业学位']
const degreeNames = ['工学硕士', '理学硕士', '管理学硕士', '医学硕士', '文学硕士']

const steps = ['提交申请', '学院审核', '学校审核', '学位评定', '授予学位']

const conditions = ref([
  { title: '完成培养计划', desc: '已完成所有课程学习，成绩合格', met: true },
  { title: '学术成果要求', desc: '已发表/录用学术论文1篇', met: true },
  { title: '学位论文', desc: '论文已提交并通过查重', met: true },
  { title: '答辩资格', desc: '已通过中期考核和预答辩', met: false }
])

const onDegreeChange = (e) => {
  degreeIndex.value = e.detail.value
}

const onDegreeNameChange = (e) => {
  degreeNameIndex.value = e.detail.value
}

const submitApplication = () => {
  if (!researchDirection.value) {
    uni.showToast({ title: '请输入研究方向', icon: 'none' })
    return
  }
  if (!supervisorName.value) {
    uni.showToast({ title: '请输入导师姓名', icon: 'none' })
    return
  }
  
  uni.showModal({
    title: '确认提交',
    content: '确定要提交学位申请吗？提交后将无法修改。',
    success: (res) => {
      if (res.confirm) {
        hasApplied.value = true
        uni.showToast({ title: '提交成功', icon: 'success' })
      }
    }
  })
}
</script>

<style lang="scss" scoped>
.container {
  padding: 20rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.form-item {
  margin-bottom: 30rpx;
  
  .label {
    font-size: 28rpx;
    color: #606266;
    display: block;
    margin-bottom: 16rpx;
    
    &.required::before {
      content: '*';
      color: #f56c6c;
      margin-right: 8rpx;
    }
  }
  
  input, textarea {
    width: 100%;
    padding: 24rpx;
    background-color: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    box-sizing: border-box;
    border: none;
  }
  
  textarea {
    min-height: 120rpx;
  }
  
  .picker-value {
    padding: 24rpx;
    background-color: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #303133;
  }
}

.submit-btn {
  width: 100%;
  height: 88rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 44rpx;
  font-size: 32rpx;
  font-weight: 600;
  margin-top: 20rpx;
}

.application-status {
  text-align: center;
  padding: 40rpx 0;
  
  .status-icon {
    font-size: 80rpx;
    display: block;
    margin-bottom: 20rpx;
  }
  
  .status-title {
    font-size: 32rpx;
    font-weight: 600;
    color: #303133;
    display: block;
    margin-bottom: 10rpx;
  }
  
  .status-desc {
    font-size: 26rpx;
    color: #909399;
  }
}

.application-info {
  .info-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20rpx 0;
    border-bottom: 1rpx solid #f0f0f0;
    
    &:last-child {
      border-bottom: none;
    }
    
    .info-label {
      font-size: 26rpx;
      color: #606266;
    }
    
    .info-value {
      font-size: 26rpx;
      color: #303133;
      font-weight: 500;
    }
  }
}

.progress-steps {
  display: flex;
  justify-content: space-between;
  margin-top: 40rpx;
  padding-top: 40rpx;
  border-top: 1rpx solid #f0f0f0;
  
  .step-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 1;
    position: relative;
    
    &::before {
      content: '';
      position: absolute;
      top: 16rpx;
      left: calc(50% + 20rpx);
      width: calc(100% - 40rpx);
      height: 2rpx;
      background-color: #e4e7ed;
    }
    
    &:last-child::before {
      display: none;
    }
    
    &.active::before {
      background-color: #409eff;
    }
    
    .step-dot {
      width: 32rpx;
      height: 32rpx;
      border-radius: 50%;
      background-color: #e4e7ed;
      margin-bottom: 12rpx;
      z-index: 1;
    }
    
    &.active .step-dot {
      background-color: #409eff;
    }
    
    &.done .step-dot {
      background-color: #67c23a;
    }
    
    .step-label {
      font-size: 20rpx;
      color: #909399;
      text-align: center;
    }
    
    &.active .step-label {
      color: #409eff;
      font-weight: 500;
    }
  }
}

.condition-item {
  display: flex;
  align-items: flex-start;
  padding: 20rpx 0;
  border-bottom: 1rpx solid #f0f0f0;
  
  &:last-child {
    border-bottom: none;
  }
  
  .condition-icon {
    width: 40rpx;
    height: 40rpx;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24rpx;
    margin-right: 20rpx;
    flex-shrink: 0;
    
    &.met {
      background-color: #f0f9eb;
      color: #67c23a;
    }
    
    &.not-met {
      background-color: #fdf6ec;
      color: #e6a23c;
    }
  }
  
  .condition-content {
    flex: 1;
    
    .condition-title {
      font-size: 28rpx;
      color: #303133;
      display: block;
      margin-bottom: 8rpx;
    }
    
    .condition-desc {
      font-size: 24rpx;
      color: #909399;
    }
  }
}
</style>
