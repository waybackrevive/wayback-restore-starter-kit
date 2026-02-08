# 📋 Website Recovery Workflow Guide

> Step-by-step guide for restoring websites from the Wayback Machine

## 🎯 Overview

This guide walks you through the professional website recovery process from start to finish.

**Estimated Time:**
- Small site (< 50 pages): 2-5 days
- Medium site (50-500 pages): 1-2 weeks
- Large site (500+ pages): 2-4 weeks

**Skill Level:**
- Basic: Can follow with no coding experience
- Intermediate: Requires HTML/CSS knowledge
- Advanced: Requires programming skills

---

## Phase 1: Analysis & Planning (1-2 days)

### Step 1.1: Analyze Archive Coverage

Use our [Wayback Site Analyzer](https://github.com/your-username/wayback-site-analyzer)

```bash
python analyzer.py yourdomain.com
```

**Document:**
- Total snapshots available
- Date range of coverage
- Missing years/gaps
- Archive health score

### Step 1.2: Extract URL Inventory

Use our [Wayback URL Extractor](https://github.com/your-username/wayback-url-extractor)

```bash
python extractor.py yourdomain.com --format csv
```

**Review the CSV:**
- How many pages total?
- What content types? (HTML, images, PDFs, etc.)
- Any patterns in URLs?
- Priority pages to recover?

### Step 1.3: Create Priority List

Rank pages by importance:

**High Priority:**
- Homepage
- About page
- Contact information
- Key product/service pages
- Popular blog posts

**Medium Priority:**
- Supporting pages
- Archive pages
- Category pages

**Low Priority:**
- Old news
- Outdated content
- Duplicate pages

### Step 1.4: Set Up Project

```bash
# Copy this template
cp -r wayback-restore-starter-kit mysite-recovery
cd mysite-recovery

# Update PROJECT_INFO.md with your details
```

---

## Phase 2: Download & Extract (2-3 days)

### Step 2.1: Download HTML Pages

**Manual Method (Small Sites):**
1. Visit archive.org
2. Enter URL
3. Select snapshot date
4. Save pages to `/source/html/`

**Automated Method (Larger Sites):**
```bash
python scripts/download.py --domain yourdomain.com --urls urls.txt --output source/html/
```

**Pro Tips:**
- Download from newest good snapshot
- Keep original filenames
- Preserve directory structure
- Don't overwhelm archive.org (rate limit)

### Step 2.2: Download Assets

Assets include: images, CSS, JavaScript, fonts, PDFs, etc.

**Strategy:**
1. Extract asset URLs from HTML
2. Download from archive
3. Organize by type in `/source/assets/`
4. Document missing assets

**Script:**
```bash
python scripts/download_assets.py --source source/html/ --output source/assets/
```

### Step 2.3: Create Metadata

Document what you downloaded:

**In `/source/metadata/`:**
- `download_log.csv` - What, when, from which snapshot
- `missing_files.txt` - What couldn't be downloaded
- `url_mapping.csv` - Old URL → archived URL

---

## Phase 3: Cleaning & Restoration (3-5 days)

### Step 3.1: Remove Archive Wrappers

Wayback Machine adds its own code to pages. Remove:

```html
<!-- Remove this Wayback toolbar code -->
<script src="//archive.org/..."></script>
<div id="wm-ipp-base">...</div>
```

**Automated:**
```bash
python scripts/clean.py --source source/html/ --output restored/pages/
```

### Step 3.2: Fix Asset Paths

Update broken links:

**Before:**
```html
<img src="http://web.archive.org/web/20200101/http://example.com/image.jpg">
```

**After:**
```html
<img src="/assets/images/image.jpg">
```

**Script handles:**
- Image tags
- CSS links
- JavaScript includes
- PDF links
- Font references

### Step 3.3: Fix Internal Links

Update page-to-page links:

**Before:**
```html
<a href="/old-structure/about.html">About</a>
```

**After:**
```html
<a href="/about">About</a>
```

### Step 3.4: Restore Functionality

**Forms:**
- Update action URLs
- Add new backend (if needed)
- Connect to email service

**Search:**
- Implement new search
- Use Google Site Search or Algolia

**Comments:**
- Lost from archive (usually)
- Consider disabling or new system

### Step 3.5: Test Locally

```bash
# Simple Python server
cd restored/
python -m http.server 8000

# Visit: http://localhost:8000
```

**Check:**
- All pages load
- Images appear
- Links work
- Mobile responsive
- No console errors

---

## Phase 4: Optimization & SEO (1-2 days)

### Step 4.1: Create Redirect Map

Map old URLs to new URLs:

**In `config/redirects.csv`:**
```csv
old_url,new_url,type
/old-page.html,/old-page,301
/blog/2020/01/post,/blog/post,301
```

**Why Important:**
- Preserve SEO rankings
- Don't lose backlinks
- Better user experience

### Step 4.2: Generate Sitemap

```bash
python scripts/generate_sitemap.py --source restored/ --domain yourdomain.com
```

Saves to: `config/sitemap.xml`

### Step 4.3: Optimize Images

```bash
# Compress images
python scripts/optimize_images.py --source restored/assets/images/

# Typical savings: 40-60% file size
```

### Step 4.4: Add Meta Tags

For each page, ensure:
```html
<meta name="description" content="...">
<meta name="keywords" content="...">
<meta property="og:title" content="...">
<meta property="og:description" content="...">
<meta property="og:image" content="...">
```

### Step 4.5: Performance Testing

**Tools:**
- Google PageSpeed Insights
- GTmetrix
- WebPageTest

**Target:**
- Load time < 3 seconds
- Mobile score > 80
- All images optimized

---

## Phase 5: Deployment (1 day)

### Step 5.1: Choose Hosting

**Recommended Platforms:**

**Netlify** (Static sites, free tier)
```bash
npm install -g netlify-cli
netlify deploy --dir=restored/
```

**Vercel** (Next.js, static sites)
```bash
npm install -g vercel
vercel --prod
```

**Traditional Hosting** (cPanel, etc.)
- Upload via FTP
- Configure web server
- Set up redirects

### Step 5.2: Configure Domain

1. Update DNS records
2. Point to new hosting
3. Wait for propagation (24-48 hours)

### Step 5.3: Set Up Redirects

**Netlify** (`_redirects` file):
```
/old-page.html  /old-page  301
/blog/*         /blog/:splat  301
```

**Apache** (`.htaccess`):
```apache
Redirect 301 /old-page.html /old-page
```

**Nginx** (`nginx.conf`):
```nginx
rewrite ^/old-page.html$ /old-page permanent;
```

### Step 5.4: Test Production

**Checklist:**
- [ ] Homepage loads
- [ ] All pages accessible
- [ ] Images display correctly
- [ ] Links work
- [ ] Redirects work
- [ ] SSL certificate active
- [ ] Mobile responsive

### Step 5.5: Submit to Search Engines

**Google:**
1. Set up Google Search Console
2. Submit sitemap
3. Request reindexing of key pages

**Bing:**
1. Set up Bing Webmaster Tools
2. Submit sitemap

---

## 📊 Progress Tracking

Use `docs/RECOVERY_LOG.md` to track progress:

```markdown
## Week 1
- [x] Analyzed archive coverage
- [x] Extracted 1,234 URLs
- [x] Downloaded 850 HTML pages
- [ ] Downloaded all assets

## Week 2
- [ ] Clean HTML pages
- [ ] Fix asset paths
- [ ] Test locally
```

---

## 🆘 When to Get Professional Help

**Consider hiring pros if:**
- Site has > 500 pages
- Database-driven content
- E-commerce functionality
- Complex forms/user accounts
- Time-sensitive recovery
- No technical experience
- SEO is critical

**We handle the complex stuff:**
- Database reconstruction
- Dynamic functionality
- E-commerce systems
- Advanced SEO migration
- Custom development

### 👉 [Get Help → waybackrevive.com/contact](https://waybackrevive.com/contact)

---

## ✅ Completion Checklist

Before considering project complete:

**Content:**
- [ ] All priority pages restored
- [ ] Images displaying correctly
- [ ] PDFs and downloads working
- [ ] Internal links fixed

**Technical:**
- [ ] Site tested locally
- [ ] Deployed to production
- [ ] Domain configured
- [ ] SSL certificate active

**SEO:**
- [ ] Redirects configured
- [ ] Sitemap generated
- [ ] Meta tags added
- [ ] Search Console set up

**Documentation:**
- [ ] Recovery log complete
- [ ] Known issues documented
- [ ] Deployment guide written
- [ ] Backup created

---

## 💡 Pro Tips

1. **Start Small** - Restore homepage first, then expand
2. **Backup Everything** - Before any major changes
3. **Test Often** - Don't wait until the end
4. **Document Issues** - You'll forget details
5. **Ask for Help** - Professional recovery available

---

<p align="center">
  <strong>Questions? Need Help?</strong><br>
  📧 hello@waybackrevive.com<br>
  🔗 <a href="https://waybackrevive.com">waybackrevive.com</a>
</p>
