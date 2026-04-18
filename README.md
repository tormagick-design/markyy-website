# MarkYeye Culture 网站部署指南

## 📋 项目结构

```
markyy-/
├── index.html          # 主页
├── products.html       # 产品页
├── product-detail.html # 产品详情页
├── company.html        # 公司页
├── images/             # 图片和视频文件夹
├── README.md           # 本文档
└── robots.txt          # 搜索引擎配置
```

---

## 🚀 部署方案一：GitHub Pages（免费推荐）

### 步骤 1：注册 GitHub 账号
1. 访问 https://github.com
2. 点击 "Sign up" 注册账号

### 步骤 2：创建仓库
1. 登录后点击右上角的 "+" → "New repository"
2. 仓库名称：`markyy-website`（或其他你喜欢的名字）
3. 选择 "Public"（公开）
4. 点击 "Create repository"

### 步骤 3：上传文件
1. 点击 "uploading an existing file"
2. 将整个项目文件夹中的所有文件拖拽上传
3. 点击 "Commit changes"

### 步骤 4：开启 GitHub Pages
1. 进入仓库的 "Settings"
2. 左侧菜单找到 "Pages"
3. 在 "Build and deployment" 下：
   - Source: 选择 `Deploy from a branch`
   - Branch: 选择 `main` 或 `master`
   - Folder: 选择 `/ (root)`
4. 点击 "Save"

### 步骤 5：访问网站
- 等待几分钟，网站就会上线
- 访问地址：`https://你的用户名.github.io/仓库名/`

---

## 🎯 部署方案二：Vercel（免费，速度快）

### 步骤 1：注册 Vercel
1. 访问 https://vercel.com
2. 使用 GitHub 账号登录

### 步骤 2：导入项目
1. 点击 "Add New..." → "Project"
2. 选择刚才上传到 GitHub 的仓库
3. 点击 "Import"

### 步骤 3：配置并部署
1. 保持默认设置即可
2. 点击 "Deploy"
3. 等待 1-2 分钟

### 步骤 4：访问网站
- 部署完成后会显示访问地址
- 通常格式：`https://项目名.vercel.app`

---

## 🌐 部署方案三：Netlify（免费，拖拽上传）

### 最简单的方式
1. 访问 https://www.netlify.com
2. 注册账号
3. 登录后直接把你的项目文件夹拖拽到页面中央
4. 等待上传完成，网站就上线了！

---

## 💳 部署方案四：购买域名 + 云服务器（专业方案）

### 1. 购买域名
推荐平台：
- 阿里云：https://wanwang.aliyun.com
- 腾讯云：https://dnspod.cloud.tencent.com
- 价格：约 50-100 元/年

### 2. 购买云服务器
推荐：
- 阿里云轻量应用服务器：约 50-100 元/月
- 腾讯云轻量应用服务器：约 50-100 元/月

### 3. 上传文件
使用 FTP 工具（如 FileZilla）或 Git 上传网站文件

### 4. 配置域名解析
在域名管理后台添加 DNS 记录，指向你的服务器 IP

---

## 🔍 SEO 优化（让搜索引擎搜到）

### 已完成的优化
✅ 添加了 meta description（网站描述）
✅ 添加了 meta keywords（关键词）
✅ 添加了 Open Graph 标签（分享时的预览）
✅ 创建了 robots.txt（搜索引擎爬虫配置）

### 提交到搜索引擎
1. **百度搜索资源平台**：https://ziyuan.baidu.com
   - 注册并登录
   - 添加你的网站
   - 提交 sitemap

2. **Google Search Console**：https://search.google.com/search-console
   - 注册并登录
   - 添加你的网站
   - 提交 sitemap

---

## 📱 网站功能清单

- ✅ 主页（带视频）
- ✅ 产品信息页
- ✅ 产品详情页（4个产品）
- ✅ 公司介绍页
- ✅ 响应式设计（自适应屏幕）
- ✅ 平滑滚动动画
- ✅ SEO 优化

---

## 🆘 常见问题

### Q: 网站上线后图片不显示？
A: 检查图片文件名是否正确，注意大小写和空格

### Q: 如何修改网站内容？
A: 修改本地文件后，重新上传到托管平台即可

### Q: 可以绑定自己的域名吗？
A: 可以！GitHub Pages、Vercel、Netlify 都支持自定义域名

---

## 📞 需要帮助？

如果部署过程中遇到问题，可以：
1. 查看对应平台的官方文档
2. 在 GitHub 上搜索相关教程
3. 联系技术支持

---

**祝你网站上线顺利！🎉**
