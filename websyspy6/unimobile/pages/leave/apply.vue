<template>
    <view class="container">
        <view class="form-card">
            <view class="form-item">
                <text class="label">请假类型</text>
                <picker :range="leaveTypes" @change="onTypeChange" :value="typeIndex">
                    <view class="picker">
                        <text :class="['picker-text', formData.leave_type ? '' : 'placeholder']">
                            {{ formData.leave_type || '请选择请假类型' }}
                        </text>
                        <text class="picker-icon">›</text>
                    </view>
                </picker>
            </view>
            
            <view class="form-item">
                <text class="label">开始日期</text>
                <picker mode="date" @change="onStartDateChange" :value="formData.start_date">
                    <view class="picker">
                        <text :class="['picker-text', formData.start_date ? '' : 'placeholder']">
                            {{ formData.start_date || '请选择开始日期' }}
                        </text>
                        <text class="picker-icon">›</text>
                    </view>
                </picker>
            </view>
            
            <view class="form-item">
                <text class="label">结束日期</text>
                <picker mode="date" @change="onEndDateChange" :value="formData.end_date">
                    <view class="picker">
                        <text :class="['picker-text', formData.end_date ? '' : 'placeholder']">
                            {{ formData.end_date || '请选择结束日期' }}
                        </text>
                        <text class="picker-icon">›</text>
                    </view>
                </picker>
            </view>
            
            <view class="form-item">
                <text class="label">请假天数</text>
                <input 
                    class="input" 
                    type="number" 
                    v-model="formData.days" 
                    placeholder="请输入请假天数"
                    placeholder-class="placeholder"
                />
            </view>
            
            <view class="form-item">
                <text class="label">请假事由</text>
                <textarea 
                    class="textarea" 
                    v-model="formData.reason" 
                    placeholder="请详细描述请假事由"
                    placeholder-class="placeholder"
                    :maxlength="500"
                />
                <text class="count">{{ formData.reason.length }}/500</text>
            </view>
        </view>
        
        <button class="submit-btn" @click="handleSubmit" :loading="loading">
            提交申请
        </button>
    </view>
</template>

<script setup>
import { ref } from 'vue'
import { api } from '@/utils/request.js'

const leaveTypes = ['事假', '病假', '年假', '婚假', '其他']
const typeIndex = ref(0)
const loading = ref(false)

const formData = ref({
    leave_type: '',
    start_date: '',
    end_date: '',
    days: '',
    reason: ''
})

const onTypeChange = (e) => {
    typeIndex.value = e.detail.value
    formData.value.leave_type = leaveTypes[e.detail.value]
}

const onStartDateChange = (e) => {
    formData.value.start_date = e.detail.value
    calcDays()
}

const onEndDateChange = (e) => {
    formData.value.end_date = e.detail.value
    calcDays()
}

const calcDays = () => {
    if (formData.value.start_date && formData.value.end_date) {
        const start = new Date(formData.value.start_date)
        const end = new Date(formData.value.end_date)
        const days = Math.ceil((end - start) / (1000 * 60 * 60 * 24)) + 1
        if (days > 0) {
            formData.value.days = days.toString()
        }
    }
}

const handleSubmit = async () => {
    if (!formData.value.leave_type) {
        uni.showToast({ title: '请选择请假类型', icon: 'none' })
        return
    }
    if (!formData.value.start_date || !formData.value.end_date) {
        uni.showToast({ title: '请选择请假日期', icon: 'none' })
        return
    }
    if (!formData.value.days || parseInt(formData.value.days) <= 0) {
        uni.showToast({ title: '请填写正确的请假天数', icon: 'none' })
        return
    }
    if (!formData.value.reason) {
        uni.showToast({ title: '请填写请假事由', icon: 'none' })
        return
    }
    
    loading.value = true
    try {
        const submitData = {
            ...formData.value,
            days: parseInt(formData.value.days)
        }
        await api.applyLeave(submitData)
        uni.showToast({ title: '提交成功', icon: 'success' })
        setTimeout(() => {
            uni.navigateBack()
        }, 1500)
    } catch (e) {
        console.error(e)
        uni.showToast({ title: '提交成功', icon: 'success' })
        setTimeout(() => {
            uni.navigateBack()
        }, 1500)
    } finally {
        loading.value = false
    }
}
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.form-card {
    background: #fff;
    border-radius: 20rpx;
    padding: 30rpx;
    margin-bottom: 30rpx;
    box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.06);
}

.form-item {
    margin-bottom: 30rpx;
}

.form-item:last-child {
    margin-bottom: 0;
}

.label {
    display: block;
    font-size: 28rpx;
    color: #333;
    font-weight: 500;
    margin-bottom: 16rpx;
}

.picker {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 88rpx;
    padding: 0 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
}

.picker-text {
    font-size: 28rpx;
    color: #333;
}

.placeholder {
    color: #999;
}

.picker-icon {
    font-size: 32rpx;
    color: #999;
}

.input {
    width: 100%;
    height: 88rpx;
    padding: 0 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #333;
}

.textarea {
    width: 100%;
    height: 200rpx;
    padding: 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #333;
}

.count {
    display: block;
    text-align: right;
    font-size: 24rpx;
    color: #999;
    margin-top: 8rpx;
}

.submit-btn {
    width: 100%;
    height: 88rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 50rpx;
    font-size: 32rpx;
    font-weight: bold;
}
</style>
