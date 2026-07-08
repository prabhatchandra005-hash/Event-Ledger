const fs = require('fs');
const path = require('path');

const srcDir = 'C:\\Users\\prabh\\IdeaProjects\\Test\\src\\prabhat';
const destDir = 'C:\\Users\\prabh\\IdeaProjects\\Test';

function copyRecursive(src, dest) {
  try {
    // Create destination if it doesn't exist
    if (!fs.existsSync(dest)) {
      fs.mkdirSync(dest, { recursive: true });
    }

    // Read source directory
    const items = fs.readdirSync(src);
    
    items.forEach(item => {
      const srcPath = path.join(src, item);
      const destPath = path.join(dest, item);
      const stat = fs.statSync(srcPath);

      if (stat.isDirectory()) {
        // Recursively copy subdirectories
        copyRecursive(srcPath, destPath);
      } else {
        // Copy files
        fs.copyFileSync(srcPath, destPath);
      }
    });

    return true;
  } catch (error) {
    throw error;
  }
}

try {
  console.log('Starting copy operation...');
  console.log('Source: ' + srcDir);
  console.log('Destination: ' + destDir);
  
  copyRecursive(srcDir, destDir);
  
  console.log('Copy completed successfully!');
  console.log('\nVerifying copied files and directories:');
  
  // List the contents of destination
  function listContents(dir, indent = '') {
    try {
      const items = fs.readdirSync(dir);
      items.forEach(item => {
        const itemPath = path.join(dir, item);
        const stat = fs.statSync(itemPath);
        const relPath = path.relative(destDir, itemPath);
        if (stat.isDirectory()) {
          console.log(indent + '[DIR]  ' + relPath);
          listContents(itemPath, indent + '  ');
        } else {
          const size = stat.size;
          console.log(indent + '[FILE] ' + relPath + ' (' + size + ' bytes)');
        }
      });
    } catch (error) {
      console.error('Error listing contents: ' + error.message);
    }
  }
  
  listContents(destDir);
  
} catch (error) {
  console.error('ERROR: ' + error.message);
  process.exit(1);
}
