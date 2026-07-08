const fs = require('fs');
const path = require('path');

const baseDir = 'C:\\Users\\prabh\\IdeaProjects\\Test';
const srcBase = path.join(baseDir, 'src', 'prabhat');
const dstBase = baseDir;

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

const criticalFiles = [
    path.join(dstBase, 'gateway', 'src', 'main', 'java', 'com', 'eventledger', 'gateway', 'exception', 'DuplicateEventException.java'),
    path.join(dstBase, 'gateway', 'src', 'main', 'java', 'com', 'eventledger', 'gateway', 'exception', 'GlobalExceptionHandler.java'),
    path.join(dstBase, 'gateway', 'src', 'main', 'java', 'com', 'eventledger', 'gateway', 'exception', 'ResourceNotFoundException.java'),
    path.join(dstBase, 'account-service', 'src', 'main', 'java', 'com', 'eventledger', 'account', 'config', 'TraceIdFilter.java')
];

function copyTreeSync(src, dst) {
    try {
        if (!fs.existsSync(src)) {
            return { success: false, files: 0, error: `Source not found: ${src}` };
        }

        // Remove destination if exists
        if (fs.existsSync(dst)) {
            fs.rmSync(dst, { recursive: true, force: true });
        }

        // Create destination
        fs.mkdirSync(dst, { recursive: true });

        // Recursive copy
        function copyDir(srcPath, dstPath) {
            if (!fs.existsSync(dstPath)) {
                fs.mkdirSync(dstPath, { recursive: true });
            }

            const files = fs.readdirSync(srcPath);
            let fileCount = 0;

            files.forEach(file => {
                const srcFile = path.join(srcPath, file);
                const dstFile = path.join(dstPath, file);
                const stat = fs.statSync(srcFile);

                if (stat.isDirectory()) {
                    fileCount += copyDir(srcFile, dstFile);
                } else {
                    fs.copyFileSync(srcFile, dstFile);
                    fileCount++;
                }
            });

            return fileCount;
        }

        const fileCount = copyDir(src, dst);
        return { success: true, files: fileCount, error: null };
    } catch (e) {
        return { success: false, files: 0, error: e.message };
    }
}

console.log('=' .repeat(40));
console.log('FILE SYNCHRONIZATION');
console.log('='.repeat(40));
console.log();

let totalFiles = 0;
let successCount = 0;

for (const op of copyOperations) {
    console.log(`Copying: ${op.name}`);
    const result = copyTreeSync(op.src, op.dst);
    if (result.success) {
        console.log(`  ✓ Success - ${result.files} files copied`);
        totalFiles += result.files;
        successCount++;
    } else {
        console.log(`  ✗ ${result.error}`);
    }
    console.log();
}

console.log('='.repeat(40));
console.log('COPY SUMMARY');
console.log('='.repeat(40));
console.log(`Total operations: ${copyOperations.length}`);
console.log(`Successful: ${successCount}`);
console.log(`Total files copied: ${totalFiles}`);
console.log();

console.log('='.repeat(40));
console.log('VERIFYING CRITICAL FILES');
console.log('='.repeat(40));
console.log();

let allCriticalExist = true;
const criticalFileNames = [
    'gateway\\src\\main\\java\\com\\eventledger\\gateway\\exception\\DuplicateEventException.java',
    'gateway\\src\\main\\java\\com\\eventledger\\gateway\\exception\\GlobalExceptionHandler.java',
    'gateway\\src\\main\\java\\com\\eventledger\\gateway\\exception\\ResourceNotFoundException.java',
    'account-service\\src\\main\\java\\com\\eventledger\\account\\config\\TraceIdFilter.java'
];

for (let i = 0; i < criticalFiles.length; i++) {
    if (fs.existsSync(criticalFiles[i])) {
        console.log(`✓ ${criticalFileNames[i]}`);
    } else {
        console.log(`✗ ${criticalFileNames[i]} - NOT FOUND`);
        allCriticalExist = false;
    }
}

console.log();
console.log('='.repeat(40));
if (allCriticalExist && successCount === copyOperations.length) {
    console.log('✓ SYNCHRONIZATION COMPLETED SUCCESSFULLY');
    process.exit(0);
} else {
    console.log('✗ SYNCHRONIZATION COMPLETED WITH ISSUES');
    process.exit(1);
}
