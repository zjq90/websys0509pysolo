<template>
  <el-container style="height: 100vh">
    <el-aside width="240px" style="background-color: #2b2f3a">
      <div class="logo">
        <h3>研究生管理系统</h3>
      </div>
      <el-menu
        :default-active="activeMenu"
        background-color="#2b2f3a"
        text-color="#fff"
        active-text-color="#409eff"
        router
      >
        <el-menu-item index="/dashboard">
          <el-icon><Odometer /></el-icon>
          <span>仪表盘</span>
        </el-menu-item>
        <template v-if="user.role === 'admin'">
          <el-menu-item index="/disciplines">
            <el-icon><Reading /></el-icon>
            <span>学科管理</span>
          </el-menu-item>
          <el-menu-item index="/students">
            <el-icon><User /></el-icon>
            <span>学生管理</span>
          </el-menu-item>
        </template>
        <el-menu-item index="/theses">
          <el-icon><Document /></el-icon>
          <span>论文管理</span>
        </el-menu-item>
        <template v-if="user.role === 'admin'">
          <el-menu-item index="/theses-review">
            <el-icon><Edit /></el-icon>
            <span>论文评审</span>
          </el-menu-item>
        </template>
        <el-menu-item index="/statistics">
          <el-icon><DataAnalysis /></el-icon>
          <span>数据统计</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header style="background-color: #fff; border-bottom: 1px solid #e6e6e6; display: flex; justify-content: space-between; align-items: center; padding: 0 20px">
        <div style="font-size: 18px; font-weight: 600; color: #303133">
          {{ currentPageTitle }}
        </div>
        <el-dropdown @command="handleCommand">
          <span class="user-dropdown">
            <el-icon><User /></el-icon>
            {{ user.real_name }}
            <el-icon><ArrowDown /></el-icon>
          </span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="profile">个人中心</el-dropdown-item>
              <el-dropdown-item command="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </el-header>
      <el-main style="background-color: #f5f7fa; overflow-y: auto">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessageBox, ElMessage } from 'element-plus'
import { authAPI } from '@/api'

const router = useRouter()
const route = useRoute()

const user = ref({})

const loadUserInfo = async () => {
  try {
    const savedUser = localStorage.getItem('user')
    if (savedUser) {
      user.value = JSON.parse(savedUser)
    }
    const res = await authAPI.getUserInfo()
    user.value = res.data
    localStorage.setItem('user', JSON.stringify(res.data))
  } catch (error) {
    console.error('加载用户信息失败', error)
  }
}

const activeMenu = computed(() => route.path)

const currentPageTitle = computed(() => {
  const titles = {
    '/dashboard': '仪表盘',
    '/disciplines': '学科管理',
    '/students': '学生管理',
    '/theses': '论文管理',
    '/theses-review': '论文评审',
    '/statistics': '数据统计',
    '/profile': '个人中心'
  }
  return titles[route.path] || '研究生管理系统'
})

const handleCommand = (command) => {
  if (command === 'logout') {
    ElMessageBox.confirm('确定要退出登录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }).then(() => {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      router.push('/login')
      ElMessage.success('已退出登录')
    }).catch(() => {})
  } else if (command === 'profile') {
    router.push('/profile')
  }
}

onMounted(() => {
  loadUserInfo()
})
</script>

<style scoped>
.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.logo h3 {
  color: #fff;
  font-size: 16px;
  font-weight: 600;
}

.user-dropdown {
  display: flex;
  align-items: center;
  cursor: pointer;
  color: #606266;
  font-size: 14px;
}

.user-dropdown .el-icon {
  margin: 0 5px;
}
</style>
