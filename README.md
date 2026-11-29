# 凡·间（16bh.github.io）

Hugo + [PaperMod](https://github.com/adityatelange/hugo-PaperMod) 个人博客，本地源码工程（尚未推送到 GitHub）。

## 目录

```
content/
  posts/     正式文章，一篇文章 = 一个 xxx.md + 同名目录 xxx/ 放图片
  drafts/    草稿，只在本机构建，不进线上
  pages/     about.md / messageboard.md / website.md / archives.md 等独立页面
  about.md 等  独立页面正文（Hugo 自动映射到 /about/ 等地址）
static/images/   全站图片（/images/xxx.jpg 方式引用）
themes/hugo-PaperMod/   内嵌的主题（上游 a5d59c7，含 Hugo 0.158+ 兼容修复，勿随手升级到 v8.0）
```

## 本地预览

```bash
cd ~/project/hugo-blog
hugo server --port 1314 --bind 127.0.0.1 --buildDrafts
# 打开 http://127.0.0.1:1314/
```

## 写一篇新文章

```bash
hugo new posts/my-post.md     # 生成 content/posts/my-post.md，draft: true
```

写完把 `draft: true` 改成 `false` 就上线。地址是 `/年/月/日/文件名/`。

```markdown
---
title: "文章标题"
date: 2026-11-29T17:00:00+08:00
draft: false
categories: ["blog"]
tags: ["hugo"]
ShowToc: true
comments: false
---

正文，插图片用 `![说明](my-post/图片.png)`，图片放进同名目录。
```

可选字段：`slug`（覆盖 URL 中的文件名）、`aliases: ["/旧地址/"]`（给旧链接做跳转）。

## 线上部署

推送到 `master` 后，GitHub Actions（`.github/workflows/deploy.yml`）自动构建并发布到 Pages。

## 迁移存档（不在本仓库）

- `~/project/hugo-blog-legacy/`：旧 Hexo 源码（原 gh-pages 分支，163 篇 md 与图片目录）
- `~/Nutstore Files/obsidian/Outputs/16bh.github.io-legacy-20261129.bundle`：切换前的完整仓库镜像
- `~/Nutstore Files/obsidian/Outputs/16bh.github.io-legacy-src/`：切换前的 master（生成后的 HTML）
