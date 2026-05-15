const fs = require('fs');
const path = require('path');

const files = [
  'frontend/src/views/Login.vue',
  'frontend/src/views/Dashboard.vue',
  'frontend/src/layouts/MainLayout.vue',
  'frontend/src/views/admin/Certificates.vue',
  'frontend/src/views/admin/Colleges.vue',
  'frontend/src/views/admin/DegreeReview.vue',
  'frontend/src/views/admin/Students.vue',
  'frontend/src/views/admin/ThesisReview.vue',
  'frontend/src/views/student/Achievements.vue',
  'frontend/src/views/student/DegreeApplication.vue',
  'frontend/src/views/student/Plagiarism.vue',
  'frontend/src/views/student/Profile.vue',
  'frontend/src/views/student/Thesis.vue'
];

const baseDir = __dirname;

files.forEach(file => {
  const filePath = path.join(baseDir, file);
  if (fs.existsSync(filePath)) {
    let content = fs.readFileSync(filePath, 'utf8');
    // 只移除文件开头的空行（BOM和空白字符）
    content = content.replace(/^\s*/, '');
    fs.writeFileSync(filePath, content, 'utf8');
    console.log('Fixed:', file);
  } else {
    console.log('Not found:', file);
  }
});

console.log('Done!');
