const fs = require('fs');
const path = require('path');

const files = [
  'frontend/src/utils/api.js',
  'frontend/src/store/index.js',
  'frontend/src/router/index.js',
  'frontend/src/main.js',
  'backend/api/auth.py',
  'backend/core/security.py',
  'backend/main.py'
];

files.forEach(file => {
  const filePath = path.join(__dirname, file);
  if (fs.existsSync(filePath)) {
    let content = fs.readFileSync(filePath, 'utf8');
    content = content.replace(/^\uFEFF?/, '');
    content = content.replace(/^\s+/, '');
    fs.writeFileSync(filePath, content, 'utf8');
    console.log('Fixed:', file);
  }
});

console.log('All encoding issues fixed!');
