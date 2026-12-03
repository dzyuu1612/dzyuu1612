"""Draw the profile's original raster artwork and real contribution calendar."""

import argparse
import json
import os
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
BG = '#101917'
PANEL = '#17231F'
LINE = '#2B3F37'
WHITE = '#F2F5E9'
MUTED = '#A3B7AA'
MINT = '#ABF5C4'
AMBER = '#F6C37C'


def font(size, bold=False, mono=False):
    windows = Path('C:/Windows/Fonts')
    name = 'consola.ttf' if mono else ('segoeuib.ttf' if bold else 'segoeui.ttf')
    linux = '/usr/share/fonts/truetype/dejavu/'
    fallback = 'DejaVuSansMono.ttf' if mono else ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
    for path in [windows / name, Path(linux) / fallback]:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    raise RuntimeError('Install Segoe UI or DejaVu Sans to render the artwork.')


def canvas(width, height):
    im = Image.new('RGB', (width, height), BG)
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((0, 0, width - 1, height - 1), radius=28, outline=LINE, width=2)
    return im, draw


def text(draw, position, value, size=28, color=WHITE, bold=False, mono=False):
    draw.text(position, value, font=font(size, bold, mono), fill=color)


def node(draw, x, y, radius=7, color=MINT):
    draw.ellipse((x-radius, y-radius, x+radius, y+radius), fill=BG, outline=color, width=3)


def hero():
    im, d = canvas(1600, 520)
    for x in range(940, 1570, 32):
        for y in range(48, 460, 32):
            d.ellipse((x,y,x+2,y+2), fill=LINE)
    text(d, (70, 50), 'dzyuu1612  /  HO CHI MINH CITY', 25, MINT, mono=True)
    text(d, (63, 132), 'Nguyễn Bảo Duy', 96, bold=True)
    text(d, (70, 264), 'Artificial Intelligence · HUFLIT', 35, WHITE)
    text(d, (70, 321), 'Machine learning · NLP · Computer vision', 28, MUTED)
    d.line((70, 412, 855, 412), fill=LINE, width=2)
    d.ellipse((71,447,83,459), fill=MINT)
    text(d, (101, 436), 'OPEN TO PART-TIME AI OPPORTUNITIES', 23, MINT, mono=True)
    layers = [(1030, [170,260,350]), (1240, [138,220,302,384]), (1460,[220,302])]
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for y1 in ys1:
            for y2 in ys2:
                d.line((x1,y1,x2,y2), fill=LINE, width=2)
    d.line((1030,260,1240,302,1460,220), fill=MINT, width=4)
    for x, ys in layers:
        for y in ys:
            node(d,x,y,11,AMBER if x==1460 else MINT)
    text(d,(995,433),'DATA',22,MUTED,mono=True)
    text(d,(1195,433),'MODEL',22,MUTED,mono=True)
    text(d,(1430,433),'APP',22,MUTED,mono=True)
    im.save(ASSETS / 'hero.png', optimize=True)


def project_card(filename, category, title, stack, art):
    im, d = canvas(800, 360)
    text(d, (36,27), category.upper(),22,MINT,mono=True)
    text(d,(32,68),title,46,bold=True)
    if art == 'rank':
        for i, (w, label) in enumerate([(342,'item A'),(251,'item B'),(160,'item C')]):
            y = 156 + i*42
            d.rounded_rectangle((40,y,590,y+25),radius=6,fill=PANEL)
            d.rounded_rectangle((40,y,40+w,y+25),radius=6,fill=MINT if i==0 else '#496C59')
            text(d,(618,y-4),label,23,AMBER,mono=True)
    elif art == 'vision':
        for x in range(45,750,70):
            d.line((x,250,x+90,150),fill=LINE,width=2)
        for x,y,w,h,c in [(90,158,188,84,MINT),(410,179,250,68,AMBER)]:
            d.rounded_rectangle((x,y,x+w,y+h),radius=8,fill=PANEL,outline=c,width=2)
            d.line((x+15,y+h+13,x+50,y+h+13),fill=c,width=3)
            d.line((x+w-50,y+h+13,x+w-15,y+h+13),fill=c,width=3)
        text(d,(105,180),'car',26,MINT,mono=True)
        text(d,(425,194),'bus',26,AMBER,mono=True)
    elif art == 'emotion':
        for (x,label,w,c) in [(40,'admiration',228,MINT),(292,'gratitude',218,AMBER),(536,'relief',174,MINT)]:
            d.rounded_rectangle((x,175,x+w,227),radius=26,fill=PANEL,outline=LINE,width=2)
            text(d,(x+20,182),label,27,c,mono=True)
        d.line((60,265,720,265),fill=LINE,width=2)
        for x in [104,269,420,563,680]:
            d.ellipse((x,260,x+10,270),fill=MINT)
    else:
        d.rounded_rectangle((45,151,203,267),radius=16,outline=MINT,width=3)
        for x,y,dx,dy in [(58,165,23,23),(189,165,-23,23),(58,253,23,-23),(189,253,-23,-23)]:
            d.line((x,y,x+dx,y),fill=AMBER,width=3)
            d.line((x,y,x,y+dy),fill=AMBER,width=3)
        d.ellipse((93,181,155,240),outline=WHITE,width=3)
        d.line((225,208,290,208),fill=MINT,width=3)
        text(d,(325,155),'{',46,AMBER,mono=True)
        text(d,(369,174),'calories, protein,',24,MUTED,mono=True)
        text(d,(369,211),'carbs, fat',24,MUTED,mono=True)
        text(d,(681,202),'}',46,AMBER,mono=True)
    d.line((36,306,764,306),fill=LINE,width=2)
    text(d,(36,321),stack,22,MUTED,mono=True)
    im.save(ASSETS / filename, optimize=True)


def fetch_calendar():
    username = os.environ.get('PROFILE_USERNAME', 'dzyuu1612')
    token = os.environ.get('GH_TOKEN')
    if not token:
        raise RuntimeError('GH_TOKEN is required to fetch the real contribution calendar.')
    query = '''query($login:String!) {
      user(login:$login) { contributionsCollection {
        contributionCalendar { weeks { contributionDays {
          date contributionCount contributionLevel
        } } }
      } }
    }'''
    request = urllib.request.Request(
        'https://api.github.com/graphql',
        data=json.dumps({'query':query,'variables':{'login':username}}).encode(),
        headers={'Authorization':'Bearer '+token,'Content-Type':'application/json',
                 'User-Agent':'duy-profile-art'},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get('errors'):
        raise RuntimeError('GitHub did not return a contribution calendar.')
    return result['data']['user']['contributionsCollection']['contributionCalendar']['weeks'][-38:]


def activity():
    weeks = fetch_calendar()
    days = [day for week in weeks for day in week['contributionDays']]
    total = sum(day['contributionCount'] for day in days)
    active = sum(day['contributionCount'] > 0 for day in days)
    colors = {'NONE':'#202D26','FIRST_QUARTILE':'#34563F','SECOND_QUARTILE':'#507C58',
              'THIRD_QUARTILE':'#7BB58B','FOURTH_QUARTILE':MINT}
    im, d = canvas(1600, 390)
    text(d,(52,37),'GitHub activity',37,bold=True)
    text(d,(53,96),f'{total:,} contributions · {active} active days · latest 38 weeks',24,MUTED)
    last = days[-1]['date']
    text(d,(1160,52),f'Updated {last}',21,MUTED,mono=True)
    left, top, step, size = 54, 165, 39, 27
    last_month = None
    for col, week in enumerate(weeks):
        for day in week['contributionDays']:
            from datetime import date
            dt = date.fromisoformat(day['date'])
            row = (dt.weekday()+1)%7
            x,y = left+col*step,top+row*24
            d.rounded_rectangle((x,y,x+size,y+16),radius=3,fill=colors[day['contributionLevel']])
        first = week['contributionDays'][0]['date']
        month = first[5:7]
        if month != last_month:
            text(d,(left+col*step,133),first[:7],16,MUTED,mono=True)
            last_month = month
    d.line((54,350,1544,350),fill=LINE,width=2)
    text(d,(54,362),'dzyuu1612',17,MINT,mono=True)
    text(d,(1288,362),'GITHUB CONTRIBUTIONS',16,MUTED,mono=True)
    im.save(ASSETS/'activity.png',optimize=True)
    frames = []
    for col in range(len(weeks)):
        frame = im.copy()
        fd = ImageDraw.Draw(frame)
        x = left+col*step
        fd.rounded_rectangle((x-5,top-6,x+size+5,top+6*24+22),radius=7,outline=AMBER,width=2)
        for row in range(7):
            fd.ellipse((x+size//2-2,top+row*24+5,x+size//2+2,top+row*24+9),fill=WHITE)
        frames.append(frame)
    frames[0].save(ASSETS/'activity.gif',save_all=True,append_images=frames[1:],
                   duration=100,loop=0,optimize=True,disposal=2)
    print(f'Rendered {len(weeks)} actual weeks, {total} contributions, {len(frames)} animation frames.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--activity-only', action='store_true')
    args = parser.parse_args()
    ASSETS.mkdir(exist_ok=True)
    if not args.activity_only:
        hero()
        project_card('recommender.png','Recommendation systems','Product Recommender','PYTORCH / FASTAPI / SQLITE','rank')
        project_card('vision.png','Computer vision','TransDetect-Vid','OPENCV / YOLO11n / STREAMLIT','vision')
        project_card('emotions.png','Natural language processing','GoEmotions','TRANSFORMERS / PYTORCH / GRADIO','emotion')
        project_card('calories.png','AI application','AI Calories','KOTLIN / COMPOSE / GEMINI API','calories')
    activity()
