#!/usr/bin/env python3
"""
国学宝典 — 深色古典风 · AI 国学门户
"""

import json, os, sys
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bazi_engine import calc_bazi
from analyze import analyze_bazi

PORT = 8868

# ═══════════════════════════════════════════
# CSS 样式 — 故宫深色古典风
# ═══════════════════════════════════════════
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'PingFang SC','Hiragino Sans GB','Microsoft YaHei',serif;background:#0d0908;color:#c4b5a5;min-height:100vh}
body::before{content:'';position:fixed;top:0;left:0;width:100%;height:100%;background:radial-gradient(ellipse at 50% 0%,#1a0f0c 0%,#0d0908 60%);z-index:-1}
.container{max-width:800px;margin:0 auto;padding:16px}
a{color:#c9a96e;text-decoration:none}

/* Header */
.header{text-align:center;padding:32px 0 20px;border-bottom:1px solid #2a1f1a;margin-bottom:24px}
.header .logo{font-size:36px;color:#c9a96e;letter-spacing:8px;font-weight:bold;text-shadow:0 0 30px rgba(201,169,110,0.15)}
.header .sub{font-size:13px;color:#6b5c51;margin-top:8px;letter-spacing:4px}

/* 横批装饰 */
.decoration{display:flex;align-items:center;justify-content:center;gap:12px;margin:8px 0}
.decoration .line{flex:1;height:1px;background:linear-gradient(90deg,transparent,#c9a96e40,transparent)}
.decoration .diamond{color:#c9a96e50;font-size:10px}

/* 工具卡片 */
.tools-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-bottom:24px}
.tool-card{background:linear-gradient(135deg,#1a1210,#1c1412);border:1px solid #2a1f1a;border-radius:12px;padding:20px;text-align:center;cursor:pointer;transition:all .3s}
.tool-card:hover{border-color:#c9a96e40;box-shadow:0 4px 24px rgba(201,169,110,0.06)}
.tool-card .icon{font-size:36px;margin-bottom:8px}
.tool-card .name{font-size:16px;color:#c9a96e;font-weight:bold;letter-spacing:2px;margin-bottom:4px}
.tool-card .desc{font-size:11px;color:#6b5c51}

/* 卡片组件 */
.card{background:linear-gradient(135deg,#1a1210,#1c1412);border:1px solid #2a1f1a;border-radius:12px;padding:24px;margin-bottom:16px}
.card h2{font-size:18px;color:#c9a96e;margin-bottom:16px;text-align:center;letter-spacing:2px}

/* 表单 */
.field{margin-bottom:16px}
.field label{display:block;font-size:13px;color:#8b7b6e;margin-bottom:6px}
.field input,.field select{width:100%;padding:12px;background:#0d0908;border:1px solid #2a1f1a;border-radius:8px;color:#c4b5a5;font-size:15px;outline:none}
.field input:focus,.field select:focus{border-color:#c9a96e50}
.row{display:flex;gap:12px}
.row .field{flex:1}

/* 按钮 */
.btn{width:100%;padding:14px;background:linear-gradient(135deg,#8b1a1a,#5c1010);border:1px solid #a0522d20;border-radius:8px;color:#d4a843;font-size:16px;font-weight:bold;cursor:pointer;letter-spacing:4px;transition:all .3s}
.btn:hover{background:linear-gradient(135deg,#a02020,#6b1515)}
.btn:disabled{opacity:.5}

/* 八字展示 */
.bazi-display{display:flex;justify-content:space-around;text-align:center;padding:16px;background:#0d0908;border-radius:8px;margin:16px 0}
.bazi-display .pillar .lbl{font-size:11px;color:#6b5c51;margin-bottom:2px}
.bazi-display .pillar .gz{font-size:22px;color:#c9a96e;font-weight:bold}
.bazi-display .pillar .sub{font-size:11px;color:#8b7b6e}

/* 分析结果 */
.analysis{line-height:2;font-size:15px;color:#c4b5a5;white-space:pre-wrap}
.analysis h3{color:#c9a96e;font-size:16px;margin-top:20px;margin-bottom:8px}

/* 文章列表 */
.article-list{display:grid;gap:12px}
.article-item{background:linear-gradient(135deg,#1a1210,#1c1412);border:1px solid #2a1f1a;border-radius:10px;padding:16px;transition:all .3s}
.article-item:hover{border-color:#c9a96e30}
.article-item .title{font-size:16px;color:#c9a96e;margin-bottom:6px}
.article-item .meta{font-size:11px;color:#6b5c51}
.article-item .excerpt{font-size:13px;color:#8b7b6e;margin-top:6px;line-height:1.8}

/* 运势卡片 */
.fortune-card{text-align:center;padding:20px;background:linear-gradient(135deg,#1a1210,#1c1412);border:1px solid #c9a96e20;border-radius:12px;margin-bottom:16px}
.fortune-card .date{font-size:12px;color:#6b5c51;margin-bottom:8px}
.fortune-card .yi{color:#7a9a6e;margin:8px 0}
.fortune-card .ji{color:#a06464;margin:8px 0}

/* 底部 */
.footer{text-align:center;font-size:11px;color:#4a3f35;padding:32px 0;border-top:1px solid #1a1410;margin-top:32px}
.footer a{color:#6b5c51}

/* 加载动画 */
.loading{text-align:center;padding:40px;color:#8b7b6e;display:none}
.spinner{display:inline-block;width:28px;height:28px;border:2px solid #2a1f1a;border-top-color:#c9a96e;border-radius:50%;animation:spin 1s linear infinite;margin-bottom:8px}
@keyframes spin{to{transform:rotate(360deg)}}

/* 导航 */
.nav{display:flex;justify-content:center;gap:24px;padding:12px 0;margin-bottom:16px}
.nav a{font-size:14px;color:#8b7b6e;letter-spacing:2px;padding:6px 0;border-bottom:2px solid transparent;transition:all .2s}
.nav a:hover,.nav a.active{color:#c9a96e;border-bottom-color:#c9a96e}

/* Toast 提示 */
.toast{position:fixed;top:20px;left:50%;transform:translateX(-50%);background:#2a1f1a;color:#c9a96e;padding:12px 24px;border-radius:8px;font-size:13px;z-index:999;opacity:0;transition:opacity .3s}
.toast.show{opacity:1}
"""

# ═══════════════════════════════════════════
# JS 脚本
# ═══════════════════════════════════════════
JS = """
// 工具卡片点击跳转
document.querySelectorAll('.tool-card').forEach(card=>{
  card.addEventListener('click',()=>{
    const href=card.dataset.href;
    if(href) window.location=href;
  });
});

// 八字表单提交
const baziForm=document.getElementById('baziForm');
if(baziForm){
  baziForm.addEventListener('submit',async (e)=>{
    e.preventDefault();
    const btn=document.getElementById('submitBtn');
    const loading=document.getElementById('loading');
    const result=document.getElementById('result');
    btn.disabled=true;
    loading.style.display='block';
    result.style.display='none';

    const data={
      date:document.getElementById('birthDate').value,
      time:document.getElementById('birthTime').value,
      gender:document.getElementById('gender').value,
      place:document.getElementById('birthPlace').value
    };

    try{
      const resp=await fetch('/api/analyze',{
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body:JSON.stringify(data)
      });
      const json=await resp.json();

      // 八字展示
      document.getElementById('title').textContent=
        json.gender+' · '+json.date+' · '+json.place+' · 属'+json.bazi.shengxiao;
      document.getElementById('baziDisplay').innerHTML=
        ['年柱','月柱','日柱','时柱'].map((k,i)=>`<div class="pillar"><div class="lbl">${k}</div><div class="gz">${json.bazi.ganzhi[i]}</div><div class="sub">${json.bazi.tiangan[i]}${json.bazi.dizhi[i]}</div></div>`).join('');
      document.getElementById('analysis').innerHTML=parseMarkdown(json.analysis);
      result.style.display='block';
    }catch(e){
      showToast('推演失败: '+e.message);
    }finally{
      btn.disabled=false;
      loading.style.display='none';
    }
  });
}

function parseMarkdown(text){
  return text
    .replace(/^### (.+)/gm,'<h3>$1</h3>')
    .replace(/^## (.+)/gm,'<h3>$1</h3>')
    .replace(/\\*\\*(.+?)\\*\\*/g,'<strong style="color:#c9a96e">$1</strong>')
    .replace(/\\n/g,'<br>');
}

function showToast(msg){
  const t=document.getElementById('toast');
  t.textContent=msg;
  t.classList.add('show');
  setTimeout(()=>t.classList.remove('show'),2500);
}
"""


# ═══════════════════════════════════════════
# HTML 页面模板
# ═══════════════════════════════════════════

def base_page(title: str, body: str, active: str = "") -> str:
    nav_links = [
        ("/", "首页", "home"),
        ("/bazi", "八字", "bazi"),
        ("/naming", "取名", "naming"),
        ("/almanac", "黄历", "almanac"),
        ("/articles", "文章", "articles"),
    ]
    nav_html = "".join(
        f'<a href="{href}" class="{"active" if a == active else ""}">{name}</a>'
        for href, name, a in nav_links
    )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="theme-color" content="#0d0908">
<title>{title} · 国学宝典</title>
<style>{CSS}</style>
</head>
<body>
<div class="container">
<div class="header">
  <div class="decoration">
    <span class="line"></span><span class="diamond">◆</span><span class="line"></span>
  </div>
  <div class="logo">国 学 宝 典</div>
  <div class="sub">观天之道 · 执天之行</div>
  <div class="decoration">
    <span class="line"></span><span class="diamond">◆</span><span class="line"></span>
  </div>
</div>
<nav class="nav">{nav_html}</nav>
{body}
<div class="footer">
  <p>Powered by Ollama · 本地运行 · 隐私安全</p>
  <p style="margin-top:8px">© 2026 国学宝典 · 仅供娱乐参考</p>
</div>
</div>
<div class="toast" id="toast"></div>
<script>{JS}</script>
</body>
</html>"""


# ═══════════════════════════════════════════
# 各页面
# ═══════════════════════════════════════════

HOME_PAGE = base_page("国学宝典", """
<!-- 今日运势 -->
<div class="fortune-card">
  <div class="date" id="todayDate"></div>
  <div style="font-size:24px;margin:12px 0">☯</div>
  <p style="font-size:14px;color:#c4b5a5">知天命，尽人事</p>
  <p style="font-size:12px;color:#6b5c51;margin-top:8px">每日一签，心安即是福</p>
  <p class="yi" style="margin-top:12px">宜：静心 · 读书 · 陪伴家人</p>
  <p class="ji">忌：急躁 · 争执 · 熬夜伤身</p>
</div>

<!-- 工具入口 -->
<div class="tools-grid">
  <div class="tool-card" data-href="/bazi">
    <div class="icon">🪷</div>
    <div class="name">八字推演</div>
    <div class="desc">四柱八字 · 五行分析 · AI 解读</div>
  </div>
  <div class="tool-card" data-href="/naming">
    <div class="icon">📛</div>
    <div class="name">姓名打分</div>
    <div class="desc">五格数理 · 五行补缺 · 吉名推荐</div>
  </div>
  <div class="tool-card" data-href="/almanac">
    <div class="icon">📅</div>
    <div class="name">每日黄历</div>
    <div class="desc">宜忌 · 吉神凶煞 · 择日参考</div>
  </div>
  <div class="tool-card" data-href="/articles">
    <div class="icon">📜</div>
    <div class="name">国学文章</div>
    <div class="desc">命理 · 风水 · 养生 · 传统文化</div>
  </div>
</div>

<!-- 推荐文章 -->
<div class="card">
  <h2>📖 精选文章</h2>
  <div class="article-list" id="articlePreview">
    <div class="article-item">
      <div class="title">八字入门：如何看懂自己的命盘</div>
      <div class="meta">命理基础 · 5分钟阅读</div>
      <div class="excerpt">四柱八字看似复杂，其实只要掌握天干地支和五行生克的规律，每个人都能看懂自己的命盘...</div>
    </div>
    <div class="article-item">
      <div class="title">2026年生肖运势全解析</div>
      <div class="meta">生肖运势 · 年度预测</div>
      <div class="excerpt">十二生肖在丙午年的运势各有不同，有些生肖迎来事业高峰，有些则需谨慎行事...</div>
    </div>
    <div class="article-item">
      <div class="title">风水入门：家居布局的三个关键</div>
      <div class="meta">风水堪舆 · 实用指南</div>
      <div class="excerpt">好的家居风水并不神秘，掌握大门朝向、卧室位置和厨房布局三个要点，家宅安宁...</div>
    </div>
  </div>
</div>

<script>
const d=new Date();
const gan=['甲','乙','丙','丁','戊','己','庚','辛','壬','癸'];
const zhi=['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥'];
const yi=['静心','读书','会友','出行','开业','祭祀','纳财','祈福','订盟','修造'];
const ji=['动土','破土','安葬','诉讼','远行','嫁娶','开市'];
const y=yi[Math.floor(Math.random()*yi.length)];
const j=ji[Math.floor(Math.random()*ji.length)];
document.getElementById('todayDate').textContent=
  d.getFullYear()+'年'+(d.getMonth()+1)+'月'+d.getDate()+'日 · '+
  gan[(d.getFullYear()-4)%10]+zhi[(d.getFullYear()-4)%12]+'年';
document.querySelector('.yi').textContent='宜：静心 · 读书 · '+y;
document.querySelector('.ji').textContent='忌：急躁 · 争执 · '+j;
</script>
""", "home")


BAZI_PAGE = base_page("八字推演", """
<div class="card">
  <h2>🪷 八字推演</h2>
  <form id="baziForm">
    <div class="field">
      <label>出生日期（公历）</label>
      <input type="date" id="birthDate" value="1990-01-01" required>
    </div>
    <div class="field">
      <label>出生时间</label>
      <input type="time" id="birthTime" value="12:00" required>
    </div>
    <div class="row">
      <div class="field">
        <label>出生地点</label>
        <input type="text" id="birthPlace" placeholder="例如：江苏南通" value="江苏南通">
      </div>
      <div class="field">
        <label>性别</label>
        <select id="gender">
          <option value="男">男 · 乾造</option>
          <option value="女">女 · 坤造</option>
        </select>
      </div>
    </div>
    <button type="submit" class="btn" id="submitBtn">🔮 开 始 推 演</button>
  </form>
  <p style="text-align:center;font-size:12px;color:#4a3f35;margin-top:12px">无需注册 · 无数据留存 · 仅供娱乐参考</p>
</div>

<div class="loading" id="loading">
  <div class="spinner"></div>
  <p>天机推演中，请稍候...</p>
</div>

<div class="card" id="result" style="display:none">
  <h2 id="title"></h2>
  <div class="bazi-display" id="baziDisplay"></div>
  <div class="analysis" id="analysis"></div>
</div>
""", "bazi")


NAMING_PAGE = base_page("姓名打分", """
<div class="card">
  <h2>📛 姓名打分（即将上线）</h2>
  <p style="text-align:center;color:#8b7b6e;margin:32px 0">
  五格数理 · 五行补缺 · 三才配置 · AI 解名<br><br>
  <span style="font-size:48px">🔧</span><br><br>
  功能开发中，敬请期待
  </p>
</div>
""", "naming")


ALMANAC_PAGE = base_page("每日黄历", """
<div class="card">
  <h2>📅 每日黄历（即将上线）</h2>
  <p style="text-align:center;color:#8b7b6e;margin:32px 0">
  每日宜忌 · 吉神凶煞 · 冲煞生肖 · 吉时查询<br><br>
  <span style="font-size:48px">🔧</span><br><br>
  功能开发中，敬请期待
  </p>
</div>
""", "almanac")


ARTICLES_PAGE = base_page("国学文章", """
<div class="card">
  <h2>📜 国学文章</h2>
</div>

<div class="article-list">
  <div class="article-item" onclick="window.location='/articles/bazi-rumen'">
    <div class="title">八字入门：如何看懂自己的命盘</div>
    <div class="meta">命理基础 · 2026-06-07</div>
    <div class="excerpt">四柱八字看似复杂，其实只要掌握天干地支和五行生克的规律，每个人都能看懂自己的命盘。本文从零开始，带你走进八字命理的世界。</div>
  </div>
  <div class="article-item">
    <div class="title">2026丙午年生肖运势全解析</div>
    <div class="meta">生肖运势 · 2026-06-06</div>
    <div class="excerpt">十二生肖在丙午年的运势各有不同，有些生肖迎来事业高峰，有些则需谨慎行事。详解每个生肖的财运、事业、感情、健康四大方面。</div>
  </div>
  <div class="article-item">
    <div class="title">风水入门：家居布局的三个关键</div>
    <div class="meta">风水堪舆 · 2026-06-05</div>
    <div class="excerpt">好的家居风水并不神秘，掌握大门朝向、卧室位置和厨房布局三个要点，家宅安宁。白话解读，不故弄玄虚。</div>
  </div>
  <div class="article-item">
    <div class="title">《易经》六十四卦速查手册</div>
    <div class="meta">经典解读 · 2026-06-04</div>
    <div class="excerpt">六十四卦是易经的核心，每卦六爻，蕴含天地人三才之道。本文提供简易速查，适合初学者入门。</div>
  </div>
  <div class="article-item">
    <div class="title">五行的奥秘：金木水火土如何影响你的运势</div>
    <div class="meta">五行学说 · 2026-06-03</div>
    <div class="excerpt">五行不只是五种物质，更是五种运动状态。了解自己命理中的五行分布，顺势而为，事半功倍。</div>
  </div>
</div>
""", "articles")


# ═══════════════════════════════════════════
# HTTP Server
# ═══════════════════════════════════════════

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {
            "/": HOME_PAGE,
            "/bazi": BAZI_PAGE,
            "/naming": NAMING_PAGE,
            "/almanac": ALMANAC_PAGE,
            "/articles": ARTICLES_PAGE,
        }
        if self.path in routes:
            self._html(routes[self.path])
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/api/analyze":
            self._handle_analyze()
        else:
            self.send_error(404)

    def _handle_analyze(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length))
            dt = datetime.strptime(f"{body['date']} {body['time']}", "%Y-%m-%d %H:%M")
            gender = body.get("gender", "男")
            place = body.get("place", "")

            bazi = calc_bazi(dt)
            analysis = analyze_bazi(dt, gender)

            self._json({
                "date": body["date"], "time": body["time"],
                "gender": gender, "place": place,
                "bazi": {
                    "shengxiao": bazi["生肖"],
                    "ganzhi": [bazi["八字"]["年柱"], bazi["八字"]["月柱"],
                               bazi["八字"]["日柱"], bazi["八字"]["时柱"]],
                    "tiangan": bazi["天干"], "dizhi": bazi["地支"],
                    "rishu": bazi["日主"], "rishu_wuxing": bazi["日主五行"],
                    "nayin": bazi["纳音"], "shishen": bazi["十神"],
                },
                "analysis": analysis,
            })
        except Exception as e:
            self._json_error(str(e))

    def _html(self, html):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def _json(self, data):
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

    def _json_error(self, msg):
        self.send_response(500)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps({"error": msg}, ensure_ascii=False).encode("utf-8"))

    def log_message(self, format, *args):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {args[0]}")


def main():
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"""
╔══════════════════════════════════╗
║   🏮 国学宝典 · AI 国学门户     ║
║                                  ║
║  http://localhost:{PORT}           ║
║                                  ║
║  八字 | 取名 | 黄历 | 文章      ║
╚══════════════════════════════════╝
""")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 再见")


if __name__ == "__main__":
    main()
