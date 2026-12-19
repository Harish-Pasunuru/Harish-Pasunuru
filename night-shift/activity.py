"""Render GitHub's contribution calendar as a pixel snake using the standard library."""
import json, os, urllib.request
from pathlib import Path

def fetch():
    query = """query($login:String!){user(login:$login){
    repositories(privacy:PUBLIC,ownerAffiliations:[OWNER]){totalCount}
    followers{totalCount}
    contributionsCollection { contributionCalendar {totalContributions weeks {
      contributionDays {weekday contributionCount date}
    }}}}}"""
    req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({
        'query':query,'variables':{'login':os.environ['OWNER']}}).encode(),
        headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=30) as response:
        data=json.load(response)
    if data.get('errors'):
        raise RuntimeError(data['errors'][0]['message'])
    return data['data']['user']

def render(user):
    cal=user['contributionsCollection']['contributionCalendar']
    weeks=cal['weeks']
    days=[(i,d) for i,w in enumerate(weeks) for d in w['contributionDays']]
    assert days and len(weeks)<=54
    end=days[-1][1]['date']
    stats=[(user['repositories']['totalCount'],'PUBLIC REPOS'),(user['followers']['totalCount'],'FOLLOWERS'),(cal['totalContributions'],'CONTRIBUTIONS · YEAR')]
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 278" font-family="monospace" text-anchor="middle">',
         '<title>GitHub activity for the year through '+end+'</title>',
         '<rect width="1080" height="278" fill="#13152f" rx="15"/>']
    for i,(v,name) in enumerate(stats):
        x=180+360*i
        svg.append(f'<text x="{x}" y="49" font-size="36" fill="#ffda98">{int(v):,}</text><text x="{x}" y="77" font-size="18" fill="#c9c8ff">{name}</text>')
    colors=['#292c50','#594e92','#9279d5','#e88bb6','#ffce83']
    path=[]
    for i,w in enumerate(weeks):
        for d in sorted(w['contributionDays'],key=lambda a:a['weekday'],reverse=bool(i%2)):
            x=540+(i-(len(weeks)-1)/2)*19
            y=104+19*d['weekday']
            n=d['contributionCount']
            color=colors[sum(n>=q for q in (1,3,6,10))]
            svg.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="3" fill="{color}"><title>{d["date"]} · {n}</title></rect>')
            path.append(f'{x},{y}')
    route='M'+' L'.join(path+path[-2::-1])
    svg.append('<g fill="#59f2df"><style>@media(prefers-reduced-motion:reduce){.snake{display:none}}</style><g class="snake">')
    for i in reversed(range(8)):
        r=7-i*.55
        svg.append(f'<g><rect x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" rx="3" opacity="{1-i*.09}"/>')
        if i==0:svg.append('<path fill="#161633" d="M-4 -3h3v4h-3zM1 -3h3v4h-3z"/>')
        svg.append(f'<animateMotion path="{route}" dur="55s" begin="{-1+i*.074}s" rotate="auto" repeatCount="indefinite"/></g>')
    svg.append(f'</g></g><text x="540" y="257" font-size="16" fill="#c9c8ff">GitHub calendar through {end} · Brighter squares mean more contributions</text></svg>')
    return ''.join(svg)

if __name__=='__main__':
    Path(__file__).with_name('activity.svg').write_text(render(fetch()),encoding='utf-8')
