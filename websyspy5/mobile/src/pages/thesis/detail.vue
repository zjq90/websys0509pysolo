
<template>
  <view class="container">
    <view class="card">
      <view class="thesis-header">
        <text class="thesis-title">{{ thesis.title }}</text>
        <view :class="['status-badge', thesis.status]">
          {{ statusMap[thesis.status] }}
        </view>
      </view>

      <view class="thesis-meta">
        <view class="meta-item">
          <text class="meta-label">学号：</text>
          <text class="meta-value">{{ thesis.student_no }}</text>
        </view>
        <view class="meta-item">
          <text class="meta-label">提交时间：</text>
          <text class="meta-value">{{ thesis.submit_time || '未提交' }}</text>
        </view>
      </view>
    </view>

    <view class="card">
      <view class="section-title">论文摘要</view>
      <text class="abstract-text">{{ thesis.abstract || '暂无摘要' }}</text>
    </view>

    <view class="card">
      <view class="section-title">关键词</view>
      <view class="keywords">
        <text class="keyword-tag" v-for="(keyword, index) in thesis.keywords" :key="index">
          {{ keyword }}
        </text>
      </view>
    </view>

    <view v-if="thesis.review_comment" class="card">
      <view class="section-title">审核意见</view>
      <view class="review-comment">
        <text class="comment-text">{{ thesis.review_comment }}</text>
        <text class="comment-time">{{ thesis.review_time }}</text>
      </view>
    </view>

    <view class="card">
      <view class="section-title">论文文件</view>
      <view class="file-item" v-if="thesis.file_url">
        <text class="file-icon">📄</text>
        <view class="file-info">
          <text class="file-name">{{ thesis.file_name }}</text>
          <text class="file-size">{{ thesis.file_size }}</text>
        </view>
        <button class="download-btn" @click="downloadFile">下载</button>
      </view>
      <view v-else class="empty-file">
        <text>暂无上传文件</text>
      </view>
    </view>

    <view v-if="thesis.status === 'draft'" class="action-buttons">
      <button class="action-btn outline" @click="editThesis">编辑论文</button>
      <button class="action-btn primary" @click="submitThesis">提交审核</button>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const statusMap = {
  draft: '草稿',
  reviewing: '审核中',
  approved: '已通过',
  rejected: '已退回'
}

const thesis = ref({
  id: 1,
  title: '基于深度学习的自然语言处理研究',
  student_no: '2021001001',
  submit_time: '2024-01-15 10:30',
  status: 'reviewing',
  abstract: '本文主要研究了深度学习在自然语言处理领域的应用，包括文本分类、情感分析、机器翻译等多个方向。通过对比实验，本文提出了一种基于Transformer架构的改进模型，在多个公开数据集上取得了显著的性能提升。同时，本文还探讨了预训练语言模型在下游任务中的微调策略，为自然语言处理的实际应用提供了参考。',
  keywords: ['深度学习', '自然语言处理', 'Transformer', '预训练模型'],
  review_comment: '论文结构完整，实验数据充分，建议补充相关工作的对比分析。',
  review_time: '2024-01-16 14:20',
  file_url: '/uploads/thesis.pdf',
  file_name: '基于深度学习的自然语言处理研究.pdf',
  file_size: '2.5 MB'
})

const editThesis = () => {
  uni.showToast({ title: '编辑论文', icon: 'none' })
}

const submitThesis = () => {
  uni.showModal({
    title: '提交确认',
    content: '确定要提交论文审核吗？提交后将无法修改。',
    success: (res) => {
      if (res.confirm) {
        uni.showToast({ title: '提交成功', icon: 'success' })
      }
    }
  })
}

const downloadFile = () => {
  uni.showToast({ title: '开始下载', icon: 'none' })
}

onMounted(() => {
  // 获取路由参数
  // const pages = getCurrentPages()
  // const currentPage = pages[pages.length - 1]
  // const id = currentPage.options.id
  // fetchThesisDetail(id)
})
</script>

<style lang="scss" scoped>
.container {
  padding: 20rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.thesis-header {
  margin-bottom: 30rpx;

  .thesis-title {
    font-size: 34rpx;
    font-weight: 600;
    color: #303133;
    line-height: 1.6;
    display: block;
    margin-bottom: 20rpx;
  }
}

.thesis-meta {
  padding: 20rpx;
  background-color: #f5f7fa;
  border-radius: 12rpx;

  .meta-item {
    padding: 10rpx 0;

    .meta-label {
      font-size: 26rpx;
      color: #606266;
    }

    .meta-value {
      font-size: 26rpx;
      color: #303133;
    }
  }
}

.section-title {
  font-size: 30rpx;
  font-weight: 600;
  color: #303133;
  margin-bottom: 20rpx;
}

.abstract-text {
  font-size: 28rpx;
  color: #606266;
  line-height: 1.8;
}

.keywords {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;

  .keyword-tag {
    padding: 12rpx 24rpx;
    background-color: #ecf5ff;
    color: #409eff;
    border-radius: 20rpx;
    font-size: 24rpx;
  }
}

.review-comment {
  .comment-text {
    font-size: 28rpx;
    color: #606266;
    line-height: 1.8;
    display: block;
    margin-bottom: 12rpx;
  }

  .comment-time {
    font-size: 24rpx;
    color: #909399;
  }
}

.file-item {
  display: flex;
  align-items: center;
  padding: 20rpx;
  background-color: #f5f7fa;
  border-radius: 12rpx;

  .file-icon {
    font-size: 48rpx;
    margin-right: 20rpx;
  }

  .file-info {
    flex: 1;

    .file-name {
      font-size: 28rpx;
      color: #303133;
      display: block;
      margin-bottom: 8rpx;
    }

    .file-size {
      font-size: 24rpx;
      color: #909399;
    }
  }

  .download-btn {
    padding: 12rpx 24rpx;
    background-color: #409eff;
    color: #fff;
    border: none;
    border-radius: 20rpx;
    font-size: 24rpx;
  }
}

.empty-file {
  text-align: center;
  padding: 40rpx;
  color: #909399;
  font-size: 26rpx;
}

.action-buttons {
  display: flex;
  gap: 20rpx;
  margin-top: 20rpx;

  .action-btn {
    flex: 1;
    height: 88rpx;
    line-height: 88rpx;
    border-radius: 44rpx;
    font-size: 28rpx;
    font-weight: 500;
    border: none;

    &.outline {
      background-color: #fff;
      color: #409eff;
      border: 2rpx solid #dcdfe6;
    }

    &.primary {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: #fff;
    }
  }
}
</style>
