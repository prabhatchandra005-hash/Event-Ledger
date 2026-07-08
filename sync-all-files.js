const fs = require('fs');
const path = require('path');

const baseDir = 'C:\\Users\\prabh\\IdeaProjects\\Test';
const srcBase = path.join(baseDir, 'src', 'prabhat');
const dstBase = baseDir;

// Define all copy operations
const copyOperations = [
  {
    name: 'gateway/src/main/java',
    src: path.join(srcBase, 'gateway', 'src', 'main', 'java'),
    dst: path.join(dstBase, 'gateway', 'src', 'main', 'java')
  },
  {
    name: 'account-service/src/main/java',
    src: path.join(srcBase, 'account-service', 'src', 'main', 'java'),
    dst: path.join(dstBase, 'account-service', 'src', 'main', 'java')
  },
  {
    name: 'gateway/src/main/resources',
    src: path.join(srcBase, 'gateway', 'src', 'main', 'resources'),
    dst: path.join(dstBase, 'gateway', 'src', 'main', 'resources')
  },
  {
    name: 'account-service/src/main/resources',
    src: path.join(srcBase, 'account-service', 'src', 'main', 'resources'),
    dst: path.join(dstBase, 'account-service', 'src', 'main', 'resources')
  },
  {
    name: 'gateway/src/test/java',
    src: path.join(srcBase, 'gateway', 'src', 'test', 'java'),
    dst: path.join(dstBase, 'gateway', 'src', 'test', 'java')
  }
];

// Verify critical files after copy
const criticalFiles = [
  'gateway\\src\\main\\java\\com\\eventledger\\gateway\\exception\\DuplicateEventException.java',
  'gateway\\src\\main\\java\\com\\eventledger\\gateway\\exception\\GlobalExceptionHandler.java',
  'gateway\\src\\main\\java\\com\\eventledger\\gateway\\exception\\ResourceNotFoundException.java',
  'account-service\\src\\main\\java\\com\\eventledger\\account\\config\\TraceIdFilter.java'
];

function copyRecursive(src, dst, operation) {
  try {
    if (!fs.existsSync(src)) {
      console.log(`  ✗ Source not found: ${src}`);
      return { success: false, files: 0 };
    }

    // Create destination if needed
    if (!fs.existsSync(dst)) {
      fs.mkdirSync(dst, { recursive: true });
    }

    let fileCount = 0;

    function copyDir(srcDir, dstDir) {
      const items = fs.readdirSync(srcDir);
      items.forEach(item => {
        const srcPath = path.join(srcDir, item);
        const dstPath = path.join(dstDir, item);
        const stat = fs.statSync(srcPath);

        if (stat.isDirectory()) {
          if (!fs.existsSync(dstPath)) {
            fs.mkdirSync(dstPath, { recursive: true });
          }
          copyDir(srcPath, dstPath);
        } else {
          fs.copyFileSync(srcPath, dstPath);
          fileCount++;
        }
      });
    }

    copyDir(src, dst);
    return { success: true, files: fileCount };
  } catch (error) {
    console.log(`  ✗ Error: ${error.message}`);
    return { success: false, files: 0 };
  }
}

console.log('========================================');
console.log('FILE SYNCHRONIZATION');
console.log('========================================\n');

let totalFiles = 0;
let successCount = 0;

// Execute all copy operations
copyOperations.forEach(op => {
  console.log(`Copying: ${op.name}`);
  const result = copyRecursive(op.src, op.dst, op);
  if (result.success) {
    console.log(`  ✓ Success - ${result.files} files copied`);
    totalFiles += result.files;
    successCount++;
  }
  console.log('');
});

console.log('========================================');
console.log('COPY SUMMARY');
console.log('========================================');
console.log(`Total operations: ${copyOperations.length}`);
console.log(`Successful: ${successCount}`);
console.log(`Total files copied: ${totalFiles}\n`);

console.log('========================================');
console.log('VERIFYING CRITICAL FILES');
console.log('========================================\n');

let allCriticalFilesExist = true;
criticalFiles.forEach(filePath => {
  const fullPath = path.join(dstBase, filePath);
  if (fs.existsSync(fullPath)) {
    console.log(`✓ ${filePath}`);
  } else {
    console.log(`✗ ${filePath} - NOT FOUND`);
    allCriticalFilesExist = false;
  }
});

console.log('\n========================================');
if (allCriticalFilesExist && successCount === copyOperations.length) {
  console.log('✓ SYNCHRONIZATION COMPLETED SUCCESSFULLY');
  process.exit(0);
} else {
  console.log('✗ SYNCHRONIZATION COMPLETED WITH ISSUES');
  process.exit(1);
}
