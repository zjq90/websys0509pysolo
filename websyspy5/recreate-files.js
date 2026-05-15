const fs = require('fs');
const path = require('path');

const filesToFix = [
  {
    path: 'frontend/src/views/admin/Colleges.vue',
    content: `<template>
  <div class="colleges-page">
    <el-card>
      <template #header>
        <span>学院管理</span>
      </template>
      <el-table :data="colleges" border stripe>
        <el-table-column prop="college_code" label="学院代码" width="120" />
        <el-table-column prop="college_name" label="学院名称" min-width="200" />
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" @click="handleEdit(row)">编辑</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

export default {
  name: 'CollegesPage',
  setup() {
    const colleges = ref([])
    
    const loadColleges = async () => {
      try {
        const res = await api.get('/colleges')
        colleges.value = res.data || []
      } catch (error) {
        console.error('加载学院列表失败:', error)
      }
    }
    
    const handleEdit = (row) => {
      ElMessage.info(\`编辑学院: \${row.college_name}\`)
    }
    
    onMounted(() => {
      loadColleges()
    })
    
    return {
      colleges,
      handleEdit
    }
  }
}
</script>

<style scoped>
.colleges-page {
  max-width: 1200px;
}
</style>
`
  },
  {
    path: 'frontend/src/views/admin/DegreeReview.vue',
    content: `<template>
  <div class="degree-review-page">
    <el-card>
      <template #header>
        <span>学位审核</span>
      </template>
      <el-table :data="applications" border stripe>
        <el-table-column prop="student.name" label="学生姓名" width="120" />
        <el-table-column prop="student.student_id" label="学号" width="120" />
        <el-table-column prop="application_date" label="申请日期" width="120" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ getStatusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button size="small" type="success" @click="handleApprove(row)">通过</el-button>
            <el-button size="small" type="danger" @click="handleReject(row)">驳回</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

export default {
  name: 'DegreeReview',
  setup() {
    const applications = ref([])
    
    const loadApplications = async () => {
      try {
        const res = await api.get('/degree-applications')
        applications.value = res.data || []
      } catch (error) {
        console.error('加载学位申请列表失败:', error)
      }
    }
    
    const getStatusType = (status) => {
      const map = { pending: 'warning', approved: 'success', rejected: 'danger' }
      return map[status] || 'info'
    }
    
    const getStatusText = (status) => {
      const map = { pending: '待审核', approved: '已通过', rejected: '已驳回' }
      return map[status] || status
    }
    
    const handleApprove = async (row) => {
      try {
        await ElMessageBox.confirm(\`确定通过学�?\${row.student?.name} 的学位申请吗？\`, '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'success'
        })
        ElMessage.success('审核通过')
        loadApplications()
      } catch {}
    }
    
    const handleReject = async (row) => {
      try {
        await ElMessageBox.confirm(\`确定驳回学�?\${row.student?.name} 的学位申请吗？\`, '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        ElMessage.success('已驳回')
        loadApplications()
      } catch {}
    }
    
    onMounted(() => {
      loadApplications()
    })
    
    return {
      applications,
      getStatusType,
      getStatusText,
      handleApprove,
      handleReject
    }
  }
}
</script>

<style scoped>
.degree-review-page {
  max-width: 1200px;
}
</style>
`
  },
  {
    path: 'frontend/src/views/admin/ThesisReview.vue',
    content: `<template>
  <div class="thesis-review-page">
    <el-card>
      <template #header>
        <span>论文审核</span>
      </template>
      <el-table :data="theses" border stripe>
        <el-table-column prop="student.name" label="学生姓名" width="120" />
        <el-table-column prop="title" label="论文题目" min-width="200" />
        <el-table-column prop="submission_date" label="提交日期" width="120" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ getStatusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button size="small" type="success" @click="handleApprove(row)">通过</el-button>
            <el-button size="small" type="danger" @click="handleReject(row)">驳回</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

export default {
  name: 'ThesisReview',
  setup() {
    const theses = ref([])
    
    const loadTheses = async () => {
      try {
        const res = await api.get('/theses')
        theses.value = res.data || []
      } catch (error) {
        console.error('加载论文列表失败:', error)
      }
    }
    
    const getStatusType = (status) => {
      const map = { draft: 'info', submitted: 'warning', approved: 'success', rejected: 'danger' }
      return map[status] || 'info'
    }
    
    const getStatusText = (status) => {
      const map = { draft: '草稿', submitted: '待审核', approved: '已通过', rejected: '已驳回' }
      return map[status] || status
    }
    
    const handleApprove = async (row) => {
      try {
        await ElMessageBox.confirm(\`确定通过论文 "\${row.title}" 的审核吗？\`, '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'success'
        })
        ElMessage.success('审核通过')
        loadTheses()
      } catch {}
    }
    
    const handleReject = async (row) => {
      try {
        await ElMessageBox.confirm(\`确定驳回论文 "\${row.title}" 的审核吗？\`, '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        ElMessage.success('已驳回')
        loadTheses()
      } catch {}
    }
    
    onMounted(() => {
      loadTheses()
    })
    
    return {
      theses,
      getStatusType,
      getStatusText,
      handleApprove,
      handleReject
    }
  }
}
</script>

<style scoped>
.thesis-review-page {
  max-width: 1200px;
}
</style>
`
  },
  {
    path: 'frontend/src/views/student/Achievements.vue',
    content: `<template>
  <div class="achievements-page">
    <el-card>
      <template #header>
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <span>科研成果</span>
          <el-button type="primary" @click="handleAdd">新增成果</el-button>
        </div>
      </template>
      <el-table :data="achievements" border stripe>
        <el-table-column prop="achievement_type" label="类型" width="120">
          <template #default="{ row }">
            <el-tag>{{ row.achievement_type }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="title" label="标题" min-width="200" />
        <el-table-column prop="authors" label="作者" width="150" />
        <el-table-column prop="publication_date" label="日期" width="120" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'approved' ? 'success' : 'warning'">
              {{ row.status === 'approved' ? '已审核' : '待审核' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" @click="handleView(row)">查看</el-button>
            <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

export default {
  name: 'AchievementsPage',
  setup() {
    const achievements = ref([])
    
    const loadAchievements = async () => {
      try {
        const res = await api.get('/research-achievements')
        achievements.value = res.data || []
      } catch (error) {
        console.error('加载科研成果列表失败:', error)
      }
    }
    
    const handleAdd = () => {
      ElMessage.info('新增科研成果功能开发中')
    }
    
    const handleView = (row) => {
      ElMessage.info(\`查看: \${row.title}\`)
    }
    
    const handleDelete = (row) => {
      ElMessage.info(\`删除: \${row.title}\`)
    }
    
    onMounted(() => {
      loadAchievements()
    })
    
    return {
      achievements,
      handleAdd,
      handleView,
      handleDelete
    }
  }
}
</script>

<style scoped>
.achievements-page {
  max-width: 1200px;
}
</style>
`
  },
  {
    path: 'frontend/src/views/student/DegreeApplication.vue',
    content: `<template>
  <div class="degree-application-page">
    <el-card>
      <template #header>
        <span>学位申请</span>
      </template>
      <el-form :model="form" label-width="120px">
        <el-form-item label="申请类型">
          <el-select v-model="form.degree_type" placeholder="请选择学位类型">
            <el-option label="硕士" value="master" />
            <el-option label="博士" value="doctorate" />
          </el-select>
        </el-form-item>
        <el-form-item label="申请理由">
          <el-input v-model="form.reason" type="textarea" :rows="4" placeholder="请输入申请理由" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="form.remarks" type="textarea" :rows="3" placeholder="请输入备注信息" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSubmit">提交申请</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script>
import { reactive } from 'vue'
import { ElMessage } from 'element-plus'

export default {
  name: 'DegreeApplication',
  setup() {
    const form = reactive({
      degree_type: '',
      reason: '',
      remarks: ''
    })
    
    const handleSubmit = () => {
      if (!form.degree_type) {
        ElMessage.warning('请选择学位类型')
        return
      }
      ElMessage.success('申请提交成功')
    }
    
    const handleReset = () => {
      form.degree_type = ''
      form.reason = ''
      form.remarks = ''
    }
    
    return {
      form,
      handleSubmit,
      handleReset
    }
  }
}
</script>

<style scoped>
.degree-application-page {
  max-width: 800px;
}
</style>
`
  },
  {
    path: 'frontend/src/views/student/Plagiarism.vue',
    content: `<template>
  <div class="plagiarism-page">
    <el-card>
      <template #header>
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <span>查重管理</span>
          <el-button type="primary" @click="handleUpload">上传查重报告</el-button>
        </div>
      </template>
      <el-table :data="checks" border stripe>
        <el-table-column prop="thesis.title" label="论文题目" min-width="200" />
        <el-table-column prop="check_date" label="查重日期" width="120" />
        <el-table-column prop="similarity_rate" label="重复率" width="100">
          <template #default="{ row }">
            <el-tag :type="getRateType(row.similarity_rate)">{{ row.similarity_rate }}%</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'passed' ? 'success' : 'warning'">
              {{ row.status === 'passed' ? '通过' : '待审核' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" @click="handleView(row)">查看报告</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

export default {
  name: 'PlagiarismPage',
  setup() {
    const checks = ref([])
    
    const loadChecks = async () => {
      try {
        const res = await api.get('/plagiarism-checks')
        checks.value = res.data || []
      } catch (error) {
        console.error('加载查重列表失败:', error)
      }
    }
    
    const getRateType = (rate) => {
      if (rate <= 10) return 'success'
      if (rate <= 20) return 'warning'
      return 'danger'
    }
    
    const handleUpload = () => {
      ElMessage.info('上传查重报告功能开发中')
    }
    
    const handleView = (row) => {
      ElMessage.info(\`查看报告: \${row.thesis?.title}\`)
    }
    
    onMounted(() => {
      loadChecks()
    })
    
    return {
      checks,
      getRateType,
      handleUpload,
      handleView
    }
  }
}
</script>

<style scoped>
.plagiarism-page {
  max-width: 1200px;
}
</style>
`
  },
  {
    path: 'frontend/src/views/student/Profile.vue',
    content: `<template>
  <div class="profile-page">
    <el-card>
      <template #header>
        <span>个人信息</span>
      </template>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="姓名">{{ profile.name }}</el-descriptions-item>
        <el-descriptions-item label="学号">{{ profile.student_id }}</el-descriptions-item>
        <el-descriptions-item label="性别">{{ profile.gender }}</el-descriptions-item>
        <el-descriptions-item label="学院">{{ profile.college?.college_name }}</el-descriptions-item>
        <el-descriptions-item label="专业">{{ profile.major?.major_name }}</el-descriptions-item>
        <el-descriptions-item label="导师">{{ profile.supervisor }}</el-descriptions-item>
        <el-descriptions-item label="入学日期">{{ profile.enrollment_date }}</el-descriptions-item>
        <el-descriptions-item label="学位状态">
          <el-tag :type="profile.is_degree_awarded ? 'success' : 'info'">
            {{ profile.is_degree_awarded ? '已授予' : '在读' }}
          </el-tag>
        </el-descriptions-item>
      </el-descriptions>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import api from '@/utils/api'

export default {
  name: 'StudentProfile',
  setup() {
    const profile = ref({})
    
    const loadProfile = async () => {
      try {
        const res = await api.get('/students/profile')
        profile.value = res.data || {}
      } catch (error) {
        console.error('加载个人信息失败:', error)
      }
    }
    
    onMounted(() => {
      loadProfile()
    })
    
    return {
      profile
    }
  }
}
</script>

<style scoped>
.profile-page {
  max-width: 1000px;
}
</style>
`
  },
  {
    path: 'frontend/src/views/student/Thesis.vue',
    content: `<template>
  <div class="thesis-page">
    <el-card>
      <template #header>
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <span>论文管理</span>
          <el-button type="primary" @click="handleAdd">新增论文</el-button>
        </div>
      </template>
      <el-table :data="theses" border stripe>
        <el-table-column prop="title" label="论文题目" min-width="250" />
        <el-table-column prop="advisor" label="指导教师" width="120" />
        <el-table-column prop="submission_date" label="提交日期" width="120" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ getStatusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="250">
          <template #default="{ row }">
            <el-button size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="success" @click="handleSubmit(row)" :disabled="row.status !== 'draft'">提交</el-button>
            <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

export default {
  name: 'ThesisManagement',
  setup() {
    const theses = ref([])
    
    const loadTheses = async () => {
      try {
        const res = await api.get('/theses')
        theses.value = res.data || []
      } catch (error) {
        console.error('加载论文列表失败:', error)
      }
    }
    
    const getStatusType = (status) => {
      const map = { draft: 'info', submitted: 'warning', approved: 'success', rejected: 'danger' }
      return map[status] || 'info'
    }
    
    const getStatusText = (status) => {
      const map = { draft: '草稿', submitted: '已提交', approved: '已通过', rejected: '已驳回' }
      return map[status] || status
    }
    
    const handleAdd = () => {
      ElMessage.info('新增论文功能开发中')
    }
    
    const handleEdit = (row) => {
      ElMessage.info(\`编辑论文: \${row.title}\`)
    }
    
    const handleSubmit = async (row) => {
      try {
        await ElMessageBox.confirm(\`确定提交论文 "\${row.title}" 吗？\`, '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        ElMessage.success('提交成功')
        loadTheses()
      } catch {}
    }
    
    const handleDelete = async (row) => {
      try {
        await ElMessageBox.confirm(\`确定删除论文 "\${row.title}" 吗？\`, '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        ElMessage.success('删除成功')
        loadTheses()
      } catch {}
    }
    
    onMounted(() => {
      loadTheses()
    })
    
    return {
      theses,
      getStatusType,
      getStatusText,
      handleAdd,
      handleEdit,
      handleSubmit,
      handleDelete
    }
  }
}
</script>

<style scoped>
.thesis-page {
  max-width: 1200px;
}
</style>
`
  }
];

const baseDir = __dirname;

filesToFix.forEach(file => {
  const filePath = path.join(baseDir, file.path);
  const dir = path.dirname(filePath);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  fs.writeFileSync(filePath, file.content, 'utf8');
  console.log('Recreated:', file.path);
});

console.log('All files recreated successfully!');
