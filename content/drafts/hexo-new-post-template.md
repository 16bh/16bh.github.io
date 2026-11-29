---
title: "hexo默认文章的模板修改"
date: 2016-07-06T14:41:14+08:00
slug: "hexo-new-post-template"
categories: ["blog"]
tags: ["hexo"]
summary: "新增了文章目录功能后，每次新建文章时都需要加上toc: true，修改默认的文章模板，下次新建时就不用手动输入了 直接修改/scaffolds/post.md,加入toc: true即可"
draft: true
---

> 新增了文章目录功能后，每次新建文章时都需要加上`toc: true`，修改默认的文章模板，下次新建时就不用手动输入了

直接修改`/scaffolds/post.md`,加入`toc: true`即可

```markdown
---
{{< raw >}}title: {{ title }}{{< /raw >}}
{{< raw >}}date: {{ date }}{{< /raw >}}
tags:
toc: true
---

```

