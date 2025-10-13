# Next.js CRUD Demo

这是一个基于 Next.js 的全栈 CRUD 应用示例，展示了如何将传统的 Express + React 应用迁移到 Next.js。

## 功能特性

- ✅ 完整的 CRUD 操作（创建、读取、更新、删除）
- ✅ SQLite 数据库集成
- ✅ 现代化的 UI 设计（使用 Tailwind CSS）
- ✅ TypeScript 支持
- ✅ 响应式设计
- ✅ Next.js App Router
- ✅ API Routes 实现

## 技术栈

- **框架**: Next.js 15 (App Router)
- **语言**: TypeScript
- **样式**: Tailwind CSS
- **数据库**: SQLite3
- **前端**: React 19
- **API**: Next.js API Routes

## 项目结构

```
nextjs-demo/
├── src/
│   ├── app/
│   │   ├── api/
│   │   │   └── demo/
│   │   │       ├── route.ts         # GET, POST /api/demo
│   │   │       └── [id]/
│   │   │           └── route.ts     # PUT, DELETE /api/demo/:id
│   │   ├── globals.css
│   │   ├── layout.tsx
│   │   └── page.tsx                 # 主页面 - CRUD UI
│   └── lib/
│       └── database.ts              # 数据库操作封装
├── package.json
├── tailwind.config.ts
├── tsconfig.json
└── README.md
```

## 安装与运行

1. 安装依赖：
```bash
npm install
```

2. 运行开发服务器：
```bash
npm run dev
```

3. 在浏览器中打开 [http://localhost:3000](http://localhost:3000)

## API 接口

### 获取所有记录
```
GET /api/demo
```

### 创建新记录
```
POST /api/demo
Content-Type: application/json

{
  "name": "项目名称"
}
```

### 更新记录
```
PUT /api/demo/:id
Content-Type: application/json

{
  "name": "更新后的名称"
}
```

### 删除记录
```
DELETE /api/demo/:id
```

## 数据库结构

SQLite 数据库会自动创建，包含一个 `demo` 表：

```sql
CREATE TABLE demo (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL
);
```

## 从 Express + React 迁移的改进

与原始的 Express + React 版本相比，这个 Next.js 版本提供了以下改进：

1. **统一的全栈框架**: 前端和后端代码在同一个项目中
2. **内置 API 路由**: 无需单独的 Express 服务器
3. **自动代码分割**: 更好的性能
4. **内置 TypeScript 支持**: 更好的开发体验
5. **简化的部署**: 可以部署为单个应用
6. **更好的 SEO**: 支持服务端渲染
7. **现代化工具链**: 内置 Tailwind CSS、ESLint 等

## 开发说明

- 数据库文件 `test.db` 会在项目根目录自动创建
- 所有 API 路由都支持 CORS
- 前端使用 React Hooks 进行状态管理
- 支持内联编辑功能
- 响应式设计，支持移动端

## 构建和部署

```bash
# 构建生产版本
npm run build

# 运行生产版本
npm start
```

## 许可证

MIT
