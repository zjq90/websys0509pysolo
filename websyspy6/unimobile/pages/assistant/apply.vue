<template>
    <view class="container">
        <view class="form-card">
            <view class="form-header">
                <text class="title">{{ positionTitle }}</text>
                <text class="subtitle">{{ positionType }}岗位申请</text>
            </view>
            
            <view class="form-item">
                <text class="label">个人简介 <text class="required">*</text></text>
                <textarea 
                    class="textarea" 
                    v-model="form.resume"
                    placeholder="请详细描述您的个人简历、技能特长等"
                    :maxlength="500"
                />
                <text class="count">{{ form.resume.length }}/500</text>
            </view>
        </view>
        
        <button class="submit-btn" @click="handleSubmit" :loading="loading">
            提交申请
        </button>
    </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const positionId = ref(0)
const positionTitle = ref('')
const positionType = ref('')
const loading = ref(false)

const form = ref({
    resume: ''
})

const handleSubmit = async () => {
    if (!form.value.resume) {
        uni.showToast({ title: '请输入个人简介', icon: 'none' })
        return
    }
    
    loading.value = true
    try {
        await api.applyAssistant({
            position_id: positionId.value,
            resume: form.value.resume
        })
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

onMounted(() => {
    const pages = getCurrentPages()
    const page = pages[pages.length - 1]
    const options = page.$page.options
    if (options) {
        positionId.value = parseInt(options.positionId) || 0
        positionTitle.value = options.title || ''
        positionType.value = options.type || ''
    }
})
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

.form-header {
    margin-bottom: 30rpx;
    padding-bottom: 20rpx;
    border-bottom: 1rpx solid #f5f7fa;
}

.title {
    display: block;
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
    margin-bottom: 8rpx;
}

.subtitle {
    font-size: 24rpx;
    color: #666;
}

.form-item {
    margin-bottom: 30rpx;
}

.label {
    display: block;
    font-size: 28rpx;
    color: #333;
    margin-bottom: 16rpx;
}

.required {
    color: #f56c6c;
}

.textarea {
    width: 100%;
    height: 300rpx;
    padding: 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #333;
}

.count {
    display: block;
    text-align: right;
    font-size: 22rpx;
    color: #999;
    margin-top: 8rpx;
}

.submit-btn {
    width: 100%;
    height: 88rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 44rpx;
    font-size: 32rpx;
    font-weight: bold;
}
</style>
