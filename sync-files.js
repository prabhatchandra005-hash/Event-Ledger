const fs = require('fs');
const path = require('path');

const sourceDir = path.join(__dirname, 'src', 'prabhat');
const targetDir = __dirname;

function copyFileSync(src, dest) {
  const dir = path.dirname(dest);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  fs.copyFileSync(src, dest);
}

function copyDirRecursive(src, dest) {
  // Ensure destination directory exists
  if (!fs.existsSync(dest)) {
    fs.mkdirSync(dest, { recursive: true });
  }

  const files = fs.readdirSync(src);

  files.forEach(file => {
    const srcPath = path.join(src, file);
    const destPath = path.join(dest, file);
    const stat = fs.statSync(srcPath);

    if (stat.isDirectory()) {
      // Recursively copy directory
      copyDirRecursive(srcPath, destPath);
    } else {
      // Copy file
      copyFileSync(srcPath, destPath);
      console.log(`✓ Copied: ${path.relative(targetDir, destPath)}`);
    }
  });
}

console.log(`Starting sync from ${sourceDir} to ${targetDir}\n`);

try {
  copyDirRecursive(sourceDir, targetDir);
  console.log('\n✓ Sync completed successfully!');
  
  // Verify key files
  console.log('\nVerifying key files exist:');
  const filesToCheck = [
    'gateway\\src\\main\\java\\com\\eventledger\\gateway\\service\\EventService.java',
    'account-service\\src\\main\\java\\com\\eventledger\\account\\service\\AccountService.java',
    'pom.xml',
    'README.md'
  ];
  
  let allExist = true;
  filesToCheck.forEach(file => {
    const fullPath = path.join(targetDir, file);
    if (fs.existsSync(fullPath)) {
      console.log(`  ✓ ${file}`);
    } else {
      console.log(`  ✗ ${file} - NOT FOUND`);
      allExist = false;
    }
  });
  
  if (allExist) {
    console.log('\n✓ All verification files found!');
  } else {
    console.log('\n✗ Some verification files are missing!');
    process.exit(1);
  }
} catch (error) {
  console.error('✗ Sync failed:', error.message);
  process.exit(1);
}
