CSS = """
@import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;600;700&display=swap');
:root{--navy:#1e1b4b;--main:#5b4be0;--pink:#ec4899;--bg:#f6f5ff;--muted:#64648b}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Prompt',sans-serif;background:var(--bg);color:var(--navy);line-height:1.7}
a{color:var(--main);text-decoration:none}
.wrap{max-width:1040px;margin:auto;padding:0 20px}
nav{background:#fff;box-shadow:0 2px 12px #1e1b4b12}
nav .wrap{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;padding-top:14px;padding-bottom:14px}
nav b{font-size:1.15rem}
nav a{margin-left:18px}
.hero{background:linear-gradient(120deg,#312e81,#5b4be0 55%,#ec4899);color:#fff;text-align:center;padding:76px 20px}
.hero h1{font-size:clamp(1.8rem,5vw,3rem);line-height:1.35;margin-bottom:12px}
.btn{display:inline-block;background:var(--main);color:#fff;border:0;border-radius:99px;padding:11px 28px;font:600 1rem 'Prompt',sans-serif;cursor:pointer}
.btn:hover{filter:brightness(1.1)}
.hero .btn{background:#fff;color:var(--main);margin:22px 6px 0}
h2{margin:44px 0 18px;text-align:center}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.card{background:#fff;border-radius:18px;padding:26px;box-shadow:0 8px 28px #312e8114}
.card .icon{font-size:2.2rem}
.card p{color:var(--muted)}
.form{max-width:580px;margin:36px auto}
.form h2{margin-top:0}
label{display:block;margin-top:14px;font-weight:600}
input,select{width:100%;padding:11px 14px;margin-top:4px;border:1.5px solid #d9d6f5;border-radius:10px;font:1rem 'Prompt',sans-serif;background:#fff}
input:focus,select:focus{outline:3px solid #5b4be033;border-color:var(--main)}
input[type=checkbox]{width:auto;margin-right:8px}
.form .btn{width:100%;margin-top:22px}
.error{color:#c0265c;font-size:.9rem}
.alert{background:#fff4e5;border-radius:12px;padding:14px 18px;margin:18px 0}
.code{font-size:1.9rem;font-weight:700;color:var(--main);letter-spacing:2px;text-align:center}
.table{overflow-x:auto;background:#fff;border-radius:18px;padding:12px}
table{width:100%;border-collapse:collapse;white-space:nowrap}
th,td{padding:10px 12px;border-bottom:1px solid #eceafc;text-align:left}
td form{display:inline}
td button{border:0;border-radius:8px;padding:5px 12px;cursor:pointer;color:#fff;background:#15803d}
td button.no{background:#c0265c}
.badge{border-radius:99px;padding:3px 14px;font-size:.9rem;font-weight:600}
.pending{background:#fef3c7;color:#92400e}.approved{background:#dcfce7;color:#166534}.rejected{background:#ffe4e6;color:#9f1239}
footer{text-align:center;color:var(--muted);padding:48px 20px 28px;font-size:.9rem}
"""
