#!/usr/bin/env python3
"""Hexo (hexo-bmw) -> Hugo (PaperMod) 一次性迁移脚本。

输入: ~/project/hugo-blog-legacy (旧 gh-pages 分支的 Hexo 源码)
输出: ~/project/hugo-blog/content/{posts,pages} + static/images

关键决策:
- 保留旧 URL: /:year/:month/:day/:slug/ (Hexo permalink 原样)
- 保留同名 asset 目录, 图片相对路径引用不改
- 正文里的 {{ }} 会触发 Hugo 模板解析, 包进 shortcode 原样输出
- 分类字段历史上有大量拼写错误(categorie/cagetory/cateogory...), 统一归到 categories
"""
import os
import re
import shutil
import sys
from datetime import datetime

LEGACY = os.path.expanduser("~/project/hugo-blog-legacy/source")
OUT = os.path.expanduser("~/project/hugo-blog")
POSTS_IN = os.path.join(LEGACY, "_posts")
DRAFTS_IN = os.path.join(LEGACY, "_drafts")

CATEGORY_KEYS = ["categories", "category", "categorie", "cagetory", "cagegory", "cateogory", "catory", "catecory", "catagory"]
SITE = "https://16bh.github.io"
EXTRA_PAGES = {
    # 旧 source 目录下的独立页面 {src_dir: (date, title)}
    "about": ("2016-07-06 21:02:26", "关于"),
    "messageboard": ("2017-04-12 17:23:27", "留言板"),
    "website": (None, "站点"),
}

FM_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", re.S)


def parse_post(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm, body = m.group(1), m.group(2)
    data = {"_list": []}
    for line in fm.split("\n"):
        if not line.strip():
            continue
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        data[k] = v
        data["_list"].append((k, v))
    return data, body


def unquote(v):
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
        return v[1:-1]
    return v


def parse_list(v):
    v = v.strip()
    if not v:
        return []
    if v.startswith("[") and v.endswith("]"):
        items = [x.strip() for x in v[1:-1].split(",")]
    else:
        items = [v]
    out = []
    for it in items:
        it = unquote(it.strip())
        if it:
            out.append(it)
    return out


def normalize_category(name):
    low = name.lower()
    table = {
        "read": "Reading",
        "reading": "Reading",
        "life": "Life",
        "it": "IT",
        "blog": "Blog",
        "software": "Software",
    }
    return table.get(low, name)


def parse_date(v):
    v = unquote(v).strip()
    for f in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(v, f)
        except ValueError:
            continue
    raise ValueError(v)


def wrap_braces(body):
    """把含 {{ }} 的片段包进 raw shortcode, 避免 Hugo 当模板解析。"""
    if "{{" not in body:
        return body
    out = []
    for line in body.split("\n"):
        if "{{" in line and not line.lstrip().startswith("```"):
            line = "{{< raw >}}" + line + "{{< /raw >}}"
        out.append(line)
    return "\n".join(out)


def yaml_str(v):
    return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_frontmatter(meta, body):
    lines = ["---"]
    title = unquote(meta.get("title", "").strip())
    lines.append("title: " + yaml_str(title))
    dt = parse_date(meta["date"])
    lines.append("date: " + dt.strftime("%Y-%m-%dT%H:%M:%S+08:00"))
    cats = []
    for k, v in meta["_list"]:
        if k in CATEGORY_KEYS:
            cats.extend(normalize_category(c) for c in parse_list(v))
    cats = [c for i, c in enumerate(cats) if c not in cats[:i]]
    if cats:
        lines.append("categories: [" + ", ".join(yaml_str(c) for c in cats) + "]")
    tags = []
    for k, v in meta["_list"]:
        if k == "tags":
            tags.extend(parse_list(v))
    tags = [t for i, t in enumerate(tags) if t not in tags[:i]]
    if tags:
        lines.append("tags: [" + ", ".join(yaml_str(t) for t in tags) + "]")
    if meta.get("toc", "").strip() == "true":
        lines.append("ShowToc: true")
    if meta.get("comment", "").strip() == "true":
        lines.append("comments: true")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def convert_post(src, dst, draft=False):
    text = open(src, encoding="utf-8", errors="replace").read()
    meta, body = parse_post(text)
    body = body.lstrip("\n")
    body = wrap_braces(body)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(build_frontmatter(meta, body))
        f.write(body)
    # 复制同名 asset 目录
    asset = src[:-3]
    if os.path.isdir(asset):
        shutil.copytree(asset, dst[:-3], dirs_exist_ok=True)


def main():
    if not os.path.isdir(POSTS_IN):
        sys.exit("找不到旧文章目录: " + POSTS_IN)
    posts_out = os.path.join(OUT, "content", "posts")
    pages_out = os.path.join(OUT, "content", "pages")
    for d in (posts_out, pages_out):
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d, exist_ok=True)

    n = 0
    for name in sorted(os.listdir(POSTS_IN)):
        if not name.endswith(".md"):
            continue
        src = os.path.join(POSTS_IN, name)
        slug = name[:-3].strip().replace(" ", "-")
        convert_post(src, os.path.join(posts_out, slug + ".md"))
        n += 1

    d_out = os.path.join(OUT, "content", "drafts")
    shutil.rmtree(d_out, ignore_errors=True)
    if os.path.isdir(DRAFTS_IN):
        dn = 0
        for name in sorted(os.listdir(DRAFTS_IN)):
            if not name.endswith(".md"):
                continue
            src = os.path.join(DRAFTS_IN, name)
            t = open(src, encoding="utf-8", errors="replace").read()
            meta, _ = parse_post(t)
            if "date" not in meta:
                continue
            slug = name[:-3].strip().replace(" ", "-")
            convert_post(src, os.path.join(d_out, slug + ".md"), draft=True)
            dn += 1
        print("drafts:", dn)

    for d, (date, title) in EXTRA_PAGES.items():
        src = os.path.join(LEGACY, d, "index.md")
        if not os.path.exists(src):
            continue
        text = open(src, encoding="utf-8", errors="replace").read()
        meta, body = parse_post(text)
        body = wrap_braces(body.lstrip("\n"))
        fm = ["---", "title: " + yaml_str(title)]
        if date:
            fm.append("date: " + parse_date(date).strftime("%Y-%m-%dT%H:%M:%S+08:00"))
        fm.append("---")
        with open(os.path.join(pages_out, d + ".md"), "w", encoding="utf-8") as f:
            f.write("\n".join(fm) + "\n\n" + body)

    # /images/xxx 在旧站是站点根目录资源, 拷到 static/images
    img_src = os.path.join(LEGACY, "..", "images")
    if os.path.isdir(img_src):
        shutil.copytree(img_src, os.path.join(OUT, "static", "images"), dirs_exist_ok=True)

    print("posts:", n)


if __name__ == "__main__":
    main()
