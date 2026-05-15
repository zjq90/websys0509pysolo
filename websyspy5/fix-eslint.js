const fs = require('fs');
const path = require('path');

const baseDir = __dirname;

// 修复MainLayout.vue - 移除未使用的ref
const mainLayoutPath = path.join(baseDir, 'frontend/src/layouts/MainLayout.vue');
let mainLayoutContent = fs.readFileSync(mainLayoutPath, 'utf8');
mainLayoutContent = mainLayoutContent.replace("import { ref, computed } from 'vue'", "import { computed } from 'vue'");
fs.writeFileSync(mainLayoutPath, mainLayoutContent, 'utf8');
console.log('Fixed: MainLayout.vue - removed unused ref');

// 修复Dashboard.vue - 组件名称改为多词
const dashboardPath = path.join(baseDir, 'frontend/src/views/Dashboard.vue');
let dashboardContent = fs.readFileSync(dashboardPath, 'utf8');
dashboardContent = dashboardContent.replace("name: 'Dashboard'", "name: 'DashboardPage'");
fs.writeFileSync(dashboardPath, dashboardContent, 'utf8');
console.log('Fixed: Dashboard.vue - component name');

// 修复Students.vue - 组件名称和空语句
const studentsPath = path.join(baseDir, 'frontend/src/views/admin/Students.vue');
let studentsContent = fs.readFileSync(studentsPath, 'utf8');
studentsContent = studentsContent.replace("name: 'Students'", "name: 'StudentsPage'");
studentsContent = studentsContent.replace(/} catch \{\s*\}/g, "} catch (error) { console.error(error); }");
fs.writeFileSync(studentsPath, studentsContent, 'utf8');
console.log('Fixed: Students.vue - component name and empty block');

// 修复其他文件中未使用的ElMessage
const filesToFix = [
  'frontend/src/views/admin/Certificates.vue',
  'frontend/src/views/admin/Colleges.vue',
  'frontend/src/views/admin/DegreeReview.vue',
  'frontend/src/views/admin/ThesisReview.vue',
  'frontend/src/views/student/Achievements.vue',
  'frontend/src/views/student/DegreeApplication.vue',
  'frontend/src/views/student/Plagiarism.vue',
  'frontend/src/views/student/Profile.vue',
  'frontend/src/views/student/Thesis.vue'
];

filesToFix.forEach(file => {
  const filePath = path.join(baseDir, file);
  if (fs.existsSync(filePath)) {
    let content = fs.readFileSync(filePath, 'utf8');
    // 移除未使用的ElMessage导入
    content = content.replace("import { ElMessage } from 'element-plus'", "");
    content = content.replace("import { ref, onMounted } from 'vue'\nimport { ElMessage } from 'element-plus'", "import { ref, onMounted } from 'vue'");
    // 修复组件名称为多词形式
    if (file.includes('Certificates')) {
      content = content.replace("name: 'Certificates'", "name: 'CertificatesPage'");
    }
    fs.writeFileSync(filePath, content, 'utf8');
    console.log('Fixed:', file);
  }
});

console.log('所有ESLint问题修复完成！');
