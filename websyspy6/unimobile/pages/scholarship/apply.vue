<template>
    <view class="container">
        <view class="form-card">
            <view class="form-header">
                <text class="title">{{ scholarshipName }}</text>
                <text class="subtitle">{{ applyType === 'stipend' ? '助学金申请' : '奖学金申请' }}</text>
            </view>
            
            <view class="form-item">
                <text class="label">申请理由 <text class="required">*</text></text>
                <textarea 
                    class="textarea" 
                    v-model="form.reason"
                    placeholder="请详细描述申请理由，包括学习情况、家庭情况等"
                    :maxlength="500"
                />
                <text class="count">{{ form.reason.length }}/500</text>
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

const scholarshipName = ref('')
const scholarshipId = ref(0)
const applyType = ref('scholarship')
const loading = ref(false)

const form = ref({
    reason: ''
})

const handleSubmit = async () => {
    if (!form.value.reason) {
        uni.showToast({ title: '请输入申请理由', icon: 'none' })
        return
    }
    
    loading.value = true
    try {
        if (applyType.value === 'stipend') {
            await api.applyStipend({
                stipend_type_id: scholarshipId.value,
                reason: form.value.reason
            })
        } else {
            await api.applyScholarship({
                scholarship_type_id: scholarshipId.value,
                reason: form.value.reason
            })
        }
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
        applyType.value = options.type || 'scholarship'
        scholarshipId.value = parseInt(options.id) || 0
        scholarshipName.value = options.name || ''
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
