"""/business/ にアイコンを入れる（冪等。data-ic 付きのものは再挿入しない）"""
import re,sys
P='site/business/index.html'
I={
'users':'<circle cx="9" cy="8" r="3.2"/><path d="M3 20a6 6 0 0 1 12 0M16 4.6a3.2 3.2 0 0 1 0 6.3M21 20a5.5 5.5 0 0 0-3.5-5.1"/>',
'pincheck':'<path d="M12 22s7-6.6 7-12a7 7 0 0 0-14 0c0 5.4 7 12 7 12z"/><path d="M9.3 10l1.9 1.9 3.6-3.8"/>',
'calendar':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
'person':'<circle cx="12" cy="7.5" r="3.5"/><path d="M5 21a7 7 0 0 1 14 0"/>',
'briefcase':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5.5A2.5 2.5 0 0 1 10.5 3h3A2.5 2.5 0 0 1 16 5.5V7M3 13h18"/>',
'heart':'<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.8C19.5 15.4 12 20 12 20z"/>',
'shield':'<path d="M12 3l8 3v6c0 5-3.4 8.2-8 9-4.6-.8-8-4-8-9V6z"/><path d="M8.8 12.2l2.2 2.2 4.2-4.4"/>',
'activity':'<path d="M3 12h4l3-7 4 14 3-7h4"/>',
'store':'<path d="M3 9l1.2-5h15.6L21 9M4 9h16v11H4zM9.5 20v-6h5v6"/>',
'pin':'<circle cx="12" cy="10" r="3"/><path d="M12 22s7-6.6 7-12a7 7 0 0 0-14 0c0 5.4 7 12 7 12z"/>',
'pole':'<path d="M12 3v18M6 7h12M8 11h8M9 21h6M6 7l-3 3.5M18 7l3 3.5"/>',
'idcard':'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16a3 3 0 0 1 6 0M14.5 10h3.5M14.5 14h3.5"/>',
'award':'<circle cx="12" cy="9" r="5.5"/><path d="M8.6 13.4L7 21l5-2.8 5 2.8-1.6-7.6"/>',
'star':'<path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.8l-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/>',
'monitor':'<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M7 13l3-3 2 2 4.5-4.5"/>',
'file':'<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
'video':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9l5 3-5 3z"/>',
'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
'map':'<path d="M3 6.5l6-3 6 3 6-3v14l-6 3-6-3-6 3z"/><path d="M9 3.5v14M15 6.5v14"/>',
'trophy':'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3.2 4M16 6h3a3 3 0 0 1-3.2 4M12 13v4M8 21h8M9.5 17h5"/>',
'camera':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l2-3h4l2 3"/><circle cx="12" cy="13.5" r="3.5"/>',
'target':'<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>',
'send':'<path d="M21 3L10 14M21 3l-7 18-4-7-7-4z"/>',
'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11M12 15v2"/>',
'book':'<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5zM4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
'building':'<path d="M4 21V5l8-2v18M12 9h8v12M3 21h18M7.5 8v.01M7.5 12v.01M7.5 16v.01M16 13v.01M16 17v.01"/>',
'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5L12 13l8.5-6.5"/>',
}
def svg(n,cls='ic'):return f'<span class="{cls}" data-ic="{n}" aria-hidden="true"><svg viewBox="0 0 24 24">{I[n]}</svg></span>'
s=open(P,encoding='utf-8').read()
if 'data-ic=' in s: print('already'); sys.exit()
def seq(pattern,names,repl):
  global s
  it=iter(names)
  s=re.sub(pattern,lambda m:repl(m,next(it)),s,count=len(names))
# stats
a=s.index('<div class="stats">');b=s.index('</div>\n <p class="asof"',a)
blk=s[a:b];it=iter(['users','pincheck','calendar'])
blk=re.sub(r'<div class="stat">',lambda m:'<div class="stat">'+svg(next(it)),blk);s=s[:a]+blk+s[b:]
# who-nums
a=s.index('<div class="who-nums">');b=s.index('<p class="ph-note">',a);blk=s[a:b];it=iter(['person','briefcase','users','heart'])
blk=re.sub(r'<div>(?=<b>)',lambda m:'<div>'+svg(next(it)),blk);s=s[:a]+blk+s[b:]
# uses: replace existing icons
a=s.index('<div class="uses">');b=s.index('</div>\n</div></section>',a);blk=s[a:b];it=iter(['shield','activity','store','pin','pole'])
blk=re.sub(r'<span class="ic"><svg viewBox="0 0 24 24">.*?</svg></span>',lambda m:svg(next(it)),blk);s=s[:a]+blk+s[b:]
# gets
a=s.index('<ul class="gets">');b=s.index('</ul>',a);blk=s[a:b];it=iter(['idcard','award','star','shield','monitor','file','video'])
blk=re.sub(r'<li>',lambda m:'<li>'+svg(next(it),'gi'),blk);s=s[:a]+blk+s[b:]
# types
a=s.index('<div class="types">');b=s.index('</div>\n </div>\n <p class="partner-note">',a);blk=s[a:b];it=iter(['clock','map','trophy'])
blk=re.sub(r'<div><b>(.*?)</b>(.*?)</div>',lambda m:f'<div>{svg(next(it))}<p><b>{m.group(1)}</b>{m.group(2)}</p></div>',blk);s=s[:a]+blk+s[b:]
# cases
a=s.index('<div class="cases">');b=s.index('</div>\n</div></section>',a);blk=s[a:b];it=iter(['shield','shield','book','building','store','pole'])
blk=re.sub(r'(<(?:a|div) class="case"[^>]*>)',lambda m:m.group(1)+svg(next(it),'ci'),blk);s=s[:a]+blk+s[b:]
# data flow
a=s.index('<div class="flow">',s.index('id="data"'));b=s.index('</div>\n</div></section>',a);blk=s[a:b];it=iter(['camera','target','send','lock'])
blk=re.sub(r'<div><b>',lambda m:'<div>'+svg(next(it),'fi')+'<b>',blk);s=s[:a]+blk+s[b:]
# contact
s=s.replace('<div class="contact-box">\n','<div class="contact-box">\n  '+svg('mail','mi')+'\n',1)
css='''
/* icons */
[data-ic] svg{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;display:block;width:100%;height:100%}
.stat{position:relative}.stat .ic{display:block;width:40px;height:40px;padding:9px;border-radius:12px;background:var(--sky2);color:var(--blue2);margin-bottom:12px}
.who-nums div{padding:18px 14px 16px}.who-nums .ic{display:block;width:40px;height:40px;padding:9px;border-radius:50%;background:var(--sky2);color:var(--blue2);margin:0 auto 8px}
.use .ic{color:var(--navy)}.use .ic svg{width:22px;height:22px}
.prod .gets li{display:flex;align-items:center;gap:10px}.prod .gets .gi{flex:none;width:30px;height:30px;padding:6px;border-radius:8px;background:var(--yl2);color:var(--navy)}
.types div{display:grid;grid-template-columns:44px 1fr;gap:14px;align-items:start}.types div p{margin:0}.types .ic{width:44px;height:44px;padding:10px;border-radius:12px;background:var(--sky2);color:var(--blue2)}
.case{position:relative;padding-right:56px}.case .ci{position:absolute;right:16px;top:16px;width:32px;height:32px;padding:6px;border-radius:50%;background:var(--sky);color:var(--blue2)}
.flow .fi{position:absolute;right:16px;top:18px;width:34px;height:34px;color:var(--blue2)}
.contact-box .mi{justify-self:center;width:52px;height:52px;padding:12px;border-radius:50%;background:var(--yl2);color:var(--navy)}
'''
s=s.replace('</style>\n</head>',css+'</style>\n</head>',1)
open(P,'w',encoding='utf-8').write(s);print('ok',s.count('data-ic='))
