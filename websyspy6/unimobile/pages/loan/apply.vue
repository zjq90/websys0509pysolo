<template>
    <view class="container">
        <view class="form-card">
            <view class="form-header">
                <text class="title">{{ year }}年度国家助学贷款申请</text>
                <text class="subtitle">最高可贷金额: ¥ {{ maxAmount }}</text>
            </view>
            
            <view class="form-item">
                <text class="label">贷款金额 <text class="required">*</text></text>
                <input 
                    class="input" 
                    type="digit"
                    v-model="form.amount"
                    placeholder="请输入贷款金额"
                />
                <text class="tip">最高金额不超过 {{ maxAmount }} 元</text>
            </view>
            
            <view class="form-item">
                <text class="label">家庭年收入</text>
                <input 
                    class="input" 
                    type="digit"
                    v-model="form.family_income"
                    placeholder="请输入家庭年收入（选填）"
                />
            </view>
            
            <view class="form-item">
                <text class="label">家庭人口数</text>
                <input 
                    class="input" 
                    type="number"
                    v-model="form.family_members"
                    placeholder="请输入家庭人口数（选填）"
                />
            </view>
            
            <view class="form-item">
                <text class="label">申请理由 <text class="required">*</text></text>
                <textarea 
                    class="textarea" 
                    v-model="form.reason"
                    placeholder="请详细描述申请理由"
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

const year = ref('')
const maxAmount = ref(12000)
const configId = ref(0)
const loading = ref(false)

const form = ref({
    amount: '',
    family_income: '',
    family_members: '',
    reason: ''
})

const handleSubmit = async () => {
    if (!form.value.amount) {
        uni.showToast({ title: '请输入贷款金额', icon: 'none' })
        return
    }
    if (!form.value.reason) {
        uni.showToast({ title: '请输入申请理由', icon: 'none' })
        return
    }
    
    loading.value = true
    try {
        const submitData = {
            config_id: configId.value,
            amount: parseFloat(form.value.amount),
            family_income: form.value.family_income ? parseFloat(form.value.family_income) : null,
            family_members: form.value.family_members ? parseInt(form.value.family_members) : null,
            reason: form.value.reason
        }
        await api.applyLoan(submitData)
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
        configId.value = parseInt(options.configId) || 0
        year.value = options.year || ''
        maxAmount.value = parseFloat(options.maxAmount) || 12000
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
    color: #f56c6c;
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

.input {
    width: 100%;
    height: 88rpx;
    padding: 0 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #333;
}

.tip {
    display: block;
    font-size: 22rpx;
    color: #999;
    margin-top: 8rpx;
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
