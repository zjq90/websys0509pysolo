<template>
  <div class="tutors">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>导师风采</span>
          <el-select v-model="filterMajor" placeholder="按专业筛选" style="width: 200px" clearable>
            <el-option label="全部专业" value="" />
            <el-option label="计算机科学与技术" value="1" />
            <el-option label="软件工程" value="2" />
          </el-select>
        </div>
      </template>
      <el-row :gutter="20">
        <el-col :span="12" v-for="tutor in tutors" :key="tutor.id">
          <el-card class="tutor-card" shadow="hover">
            <div class="tutor-header">
              <el-avatar :size="80" :src="tutor.avatar || 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'">
                <el-icon><User /></el-icon>
              </el-avatar>
              <div class="tutor-info">
                <h3>{{ tutor.real_name }}</h3>
                <p class="title">{{ tutor.title || '教授' }}</p>
                <p class="major">{{ tutor.major_name || '计算机科学与技术' }}</p>
              </div>
            </div>
            <div class="tutor-content">
              <div class="section">
                <h4>研究方向</h4>
                <p>{{ tutor.research_fields || '人工智能、机器学习、深度学习' }}</p>
              </div>
              <div class="section">
                <h4>学术成就</h4>
                <p>{{ tutor.achievements || '发表SCI论文20余篇，主持国家级项目3项，获得省部级奖励多项。' }}</p>
              </div>
              <div class="section">
                <h4>联系方式</h4>
                <p>{{ tutor.contact_info || 'Email: tutor@example.com' }}</p>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import request from '@/utils/request'

const tutors = ref([])
const filterMajor = ref('')

const fetchTutors = async () => {
  try {
    const data = await request({ url: '/student/tutors', method: 'get' })
    tutors.value = data
  } catch (error) {
    tutors.value = [
      { id: 1, real_name: '张教授', title: '教授', major_name: '计算机科学与技术', research_fields: '人工智能、机器学习', achievements: '发表SCI论文20余篇，主持国家级项目3项。', contact_info: 'zhang@example.com' },
      { id: 2, real_name: '李教授', title: '副教授', major_name: '软件工程', research_fields: '软件工程、分布式系统', achievements: '发表论文15篇，获得省部级奖励2项。', contact_info: 'li@example.com' },
      { id: 3, real_name: '王教授', title: '教授', major_name: '计算机科学与技术', research_fields: '数据挖掘、大数据分析', achievements: '主持多项重大科研项目，出版专著2部。', contact_info: 'wang@example.com' },
      { id: 4, real_name: '赵教授', title: '教授', major_name: '软件工程', research_fields: '软件架构、云计算', achievements: '在顶级会议发表论文多篇，企业合作经验丰富。', contact_info: 'zhao@example.com' }
    ]
  }
}

onMounted(() => {
  fetchTutors()
})
</script>

<style scoped>
.tutors {
  padding: 10px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.tutor-card {
  margin-bottom: 20px;
}

.tutor-header {
  display: flex;
  align-items: center;
  padding-bottom: 20px;
  border-bottom: 1px solid #eee;
}

.tutor-info {
  margin-left: 20px;
}

.tutor-info h3 {
  margin: 0 0 8px 0;
  color: #333;
  font-size: 20px;
}

.tutor-info .title {
  color: #409EFF;
  font-size: 14px;
  margin-bottom: 5px;
}

.tutor-info .major {
  color: #999;
  font-size: 13px;
}

.tutor-content {
  margin-top: 20px;
}

.tutor-content .section {
  margin-bottom: 15px;
}

.tutor-content .section h4 {
  margin: 0 0 8px 0;
  color: #333;
  font-size: 14px;
}

.tutor-content .section p {
  color: #666;
  line-height: 1.6;
  margin: 0;
  font-size: 13px;
}
</style>
