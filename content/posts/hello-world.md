---
title: "博客迁移到 Hugo：从这里继续写"
date: 2026-11-29T16:58:00+08:00
aliases:
  - "/hello-world/"
categories: ["Blog"]
tags: ["hugo"]
ShowToc: false
comments: false
summary: "站点从 Hexo 迁到 Hugo 与 PaperMod，文章地址保持 /年/月/日/文件名/ 不变；这里记下以后的写作方式与本地预览命令"
---

## 新博客从这里开始

这个站点从 Hexo 迁到了 **Hugo + PaperMod**，文章地址保持原来的 `/:year/:month/:day/:slug/` 不变，老链接继续可用。

![Hugo](/images/hugo.svg)

## 以后的写法

每写一篇 Markdown，就是一个 `content/posts/xxx.md` 文件：

```markdown
---
title: "文章标题"
date: 2026-11-29T17:00:00+08:00
categories: ["blog"]
tags: ["hugo"]
---
正文
```

图片放在和文章同名的目录里（`content/posts/xxx/图片.png`），Markdown 里写成 `![](xxx/图片.png)` 即可，和 Typora 的图片习惯一致。

<!--more-->

提交到 GitHub 后由 Actions 自动构建发布，不需要再装 Node 和 Hexo 依赖。
