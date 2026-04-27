const fs = require('fs');
const path = require('path');
const dir = 'vue/src/views/manager';

const files = fs.readdirSync(dir).filter(f => f.endsWith('.vue'));

for (const file of files) {
  const filePath = path.join(dir, file);
  let content = fs.readFileSync(filePath, 'utf-8');

  // Add standard padding wrapper
  content = content.replace(/<el-card>/g, '<div class="card-container"><el-card shadow="hover">');
  content = content.replace(/<\/el-card>/g, '</el-card></div>');

  // Change input style in queries
  content = content.replace(/<el-input([^>]*)placeholder="([^"]*)"([^>]*)>/g, '<el-input$1prefix-icon="el-icon-search" placeholder="$2"$3 clearable size="small">');
  
  // Style buttons to look modern
  content = content.replace(/<el-button\s+type="success"(?:\s+plain)?\s+@click="load([^"]*)"(?:[^>]*)>(.*?)<\/el-button>/g, '<el-button type="primary" size="small" icon="el-icon-search" @click="load$1">$2</el-button>');
  
  content = content.replace(/<el-button\s+type="info"(?:\s+plain)?\s+@click="reset"(?:[^>]*)>(.*?)<\/el-button>/g, '<el-button size="small" icon="el-icon-refresh" @click="reset">$1</el-button>');
  
  content = content.replace(/<el-button\s+type="primary"(?:\s+plain)?\s+@click="handleAdd"(?:[^>]*)>(.*?)<\/el-button>/g, '<el-button type="success" size="small" icon="el-icon-plus" @click="handleAdd">$1</el-button>');
  
  content = content.replace(/<el-button\s+type="danger"(?:\s+plain)?\s+@click="delBatch"(?:[^>]*)>(.*?)<\/el-button>/g, '<el-button type="danger" size="small" icon="el-icon-delete" @click="delBatch">$1</el-button>');

  // Table styling
  content = content.replace(/<el-table\s+:data="tableData"\s+stripe(?:[^>]*)>/g, '<el-table :data="tableData" stripe border style="border-radius: 8px; overflow: hidden; margin-top: 15px;" :header-cell-style="{background:\'#f5f7fa\',color:\'#606266\'}">');

  // Operations buttons
  content = content.replace(/<el-button plain type="success" @click="detail\(scope\.row\)" size="mini">详情<\/el-button>/g, '<el-button type="text" style="color: #67C23A" @click="detail(scope.row)" size="small">详情</el-button>');
  content = content.replace(/<el-button plain type="primary" @click="handleEdit\(scope\.row\)" size="mini">编辑<\/el-button>/g, '<el-button type="text" style="color: #409EFF" @click="handleEdit(scope.row)" size="small">编辑</el-button>');
  content = content.replace(/<el-button plain type="danger" size="mini" @click=del\(scope\.row\.id\)>删除<\/el-button>/g, '<el-button type="text" style="color: #F56C6C" @click="del(scope.row.id)" size="small">删除</el-button>');

  fs.writeFileSync(filePath, content);
  console.log('Updated', file);
}