"""Original pixel-art profile assets. Contribution data comes from GitHub."""

import argparse
from datetime import date
import json
import math
import os
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
INK = '#202450'
CREAM = '#FFF9E9'
PINK = '#FF86C8'
YELLOW = '#FFE389'
MINT = '#81F4C3'
BLUE = '#8CD8FF'
LAVENDER = '#C8AEFF'


def font(size, bold=False, mono=False):
    name = 'consolab.ttf' if mono else ('segoeuib.ttf' if bold else 'segoeui.ttf')
    fallback = 'DejaVuSansMono-Bold.ttf' if mono else ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
    candidates = [Path('C:/Windows/Fonts') / name,
                  Path('/usr/share/fonts/truetype/dejavu') / fallback]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    raise RuntimeError('Segoe UI or DejaVu Sans is required.')


def text(draw, xy, value, size=28, fill=INK, bold=False, mono=False):
    draw.text(xy, value, font=font(size, bold, mono), fill=fill)


def block(draw, bounds, fill, outline=None, width=1):
    draw.rectangle(bounds, fill=fill, outline=outline, width=width)


def robot(draw, x, y, step=0, scale=1):
    """A mint screen-faced explorer with an amber antenna and blue boots."""
    def rect(bounds, color):
        left, top, right, bottom = bounds
        block(draw, (x+left*scale, y+top*scale, x+right*scale, y+bottom*scale), color)
    rect((9,-5,10,0), INK)
    rect((8,-7,11,-5), YELLOW)
    rect((2,0,17,13), INK)
    rect((3,1,16,12), MINT)
    rect((5,3,14,9), '#233C67')
    rect((7,5,8,6), CREAM)
    rect((12,5,13,6), CREAM)
    rect((7,11,12,11), '#47B897')
    rect((5,14,14,22), INK)
    rect((6,14,13,20), PINK)
    rect((0,15,3,19), INK)
    rect((16,15,19,19), INK)
    shift = step % 2
    rect((5,22,8,25-shift), BLUE)
    rect((11,22,14,24+shift), BLUE)


def cloud(draw, x, y, color=CREAM):
    block(draw, (x+5,y,x+18,y+3),color)
    block(draw, (x,y+4,x+27,y+9),color)


def island(draw, x, y, width, grass=MINT):
    block(draw, (x,y,x+width,y+4), INK)
    block(draw, (x+2,y,x+width-2,y+3),grass)
    block(draw, (x+3,y+5,x+width-3,y+12),'#705C94')
    block(draw, (x+8,y+13,x+width-8,y+18),'#4F437E')
    for dx in range(12,width-8,13):
        block(draw,(x+dx,y+7,x+dx+3,y+9),'#B099C1')


def star(draw, x, y, color):
    draw.line((x-2,y,x+2,y),fill=color)
    draw.line((x,y-2,x,y+2),fill=color)


def save_gif(frames, destination, duration):
    # All frames share a palette, which keeps colour transitions stable.
    palette = frames[0].quantize(colors=128)
    frames = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    frames[0].save(destination,save_all=True,append_images=frames[1:],
                   duration=duration,loop=0,optimize=True,disposal=2)


def hero():
    frames = []
    for frame in range(36):
        scene = Image.new('RGB',(400,156),'#272251')
        d = ImageDraw.Draw(scene)
        block(d,(1,1,398,154),'#272251',LAVENDER)
        block(d,(3,3,396,152),'#272251','#544680')
        for x,y in [(258,18),(310,12),(377,29),(273,43),(350,51),(384,92),(251,116)]:
            star(d,x,y,YELLOW if (frame//9+x)%3 else PINK)
        cloud(d,273+int(math.sin(frame/18*math.pi)*3),27,'#7872A9')
        cloud(d,344,72,'#514F83')
        island(d,253,125,131)
        island(d,305,94,52,PINK)
        # A little observatory made for Duy's AI workshop.
        block(d,(330,102,371,123),INK)
        block(d,(333,104,368,121),'#7289DC')
        block(d,(338,108,349,116),YELLOW)
        block(d,(353,108,363,116),MINT)
        block(d,(328,99,373,102),LAVENDER)
        block(d,(341,88,361,98),INK)
        block(d,(344,90,358,98),BLUE)
        block(d,(347,85,354,89),PINK)
        # Three data orbs float above the route.
        for i,color in enumerate([PINK,YELLOW,BLUE]):
            x=265+i*20
            y=81+int(math.sin(frame/36*math.tau+i)*2)
            block(d,(x,y,x+5,y+5),color)
            block(d,(x+1,y+1,x+2,y+2),CREAM)
        x=266+int(frame/35*42)
        bob=1 if frame%12<6 else 0
        robot(d,x,98-bob,frame//6)
        # Keep the text area free of visual clutter.
        block(d,(8,8,242,147),'#272251')
        im=scene.resize((1600,624),Image.Resampling.NEAREST)
        dd=ImageDraw.Draw(im)
        text(dd,(56,48),'DUY’S AI WORKSHOP',27,YELLOW,mono=True)
        text(dd,(54,132),'Nguyễn Bảo Duy',91,CREAM,bold=True)
        text(dd,(59,265),'AI student at HUFLIT',37,MINT,bold=True)
        text(dd,(59,329),'Machine learning',29,BLUE,mono=True)
        text(dd,(59,375),'NLP  +  Computer vision',29,PINK,mono=True)
        block(dd,(60,463,903,465),'#63558D')
        text(dd,(60,491),'TP.HCM / REMOTE',25,YELLOW,mono=True)
        text(dd,(60,537),'Open to part-time AI opportunities',25,CREAM)
        frames.append(im)
    frames[0].save(ASSETS/'hero.png',optimize=True)
    save_gif(frames,ASSETS/'hero.gif',160)


def card(filename, category, title, stack, kind, accent, pale):
    scene=Image.new('RGB',(200,108),pale)
    d=ImageDraw.Draw(scene)
    block(d,(0,0,199,107),pale,INK,2)
    block(d,(0,0,199,5),accent)
    # Pixel corner studs connect the cards to the banner's world.
    for x in [5,192]:
        block(d,(x,9,x+2,11),INK)
        block(d,(x,98,x+2,100),INK)
    if kind=='rank':
        for i,length in enumerate([124,93,64]):
            y=49+i*10
            block(d,(14,y,166,y+5),'#D2C5EA')
            block(d,(14,y,14+length,y+5),['#7F4CD5','#AE6BEC','#D69BF1'][i])
            star(d,177,y+2,'#7F4CD5')
    elif kind=='vision':
        block(d,(12,73,187,80),'#83C9DF')
        for x in range(16,185,23):
            block(d,(x,76,x+10,76),CREAM)
        for x,y,w,h,color in [(23,55,53,17,'#4E8DE2'),(110,49,65,24,'#EB8C68')]:
            block(d,(x-5,y-5,x+w+5,y+h+5),None,'#257D99')
            block(d,(x,y,x+w,y+h),INK)
            block(d,(x+2,y+2,x+w-2,y+h-2),color)
            for xx in [x+8,x+w-12]:
                block(d,(xx,y+h-2,xx+6,y+h+3),INK)
            block(d,(x+7,y+3,x+w-8,y+7),CREAM)
    elif kind=='emotion':
        for x,y,w,color in [(20,48,45,'#FFADC9'),(79,58,43,'#D5B2FF'),(136,46,44,'#FFC984')]:
            block(d,(x,y,x+w,y+23),INK)
            block(d,(x+2,y+2,x+w-2,y+20),color)
            block(d,(x+8,y+23,x+13,y+28),INK)
            block(d,(x+10,y+21,x+12,y+24),color)
            block(d,(x+10,y+8,x+13,y+11),INK)
            block(d,(x+w-13,y+8,x+w-10,y+11),INK)
            d.line((x+18,y+15,x+w-18,y+15),fill=INK)
    else:
        block(d,(17,45,67,80),INK)
        block(d,(20,48,64,77),'#9BE6BF')
        block(d,(26,54,58,56),CREAM)
        block(d,(31,60,53,71),'#F89B80')
        d.line((79,62,104,62),fill=INK,width=2)
        d.line((99,58,104,62,99,66),fill=INK,width=2)
        for y,w,color in [(48,60,'#80C7AD'),(61,43,'#E1AF64'),(74,51,'#B594D5')]:
            block(d,(118,y,118+w,y+5),color)
    im=scene.resize((800,432),Image.Resampling.NEAREST)
    dd=ImageDraw.Draw(im)
    text(dd,(46,45),category.upper(),23,INK,mono=True)
    text(dd,(44,93),title,47,INK,bold=True)
    block(dd,(48,357,752,359),INK)
    text(dd,(48,379),stack,22,INK,mono=True)
    im.save(ASSETS/filename,optimize=True)


def fetch_calendar():
    username=os.environ.get('PROFILE_USERNAME','dzyuu1612')
    token=os.environ.get('GH_TOKEN')
    if not token:
        raise RuntimeError('GH_TOKEN is required to fetch actual contribution data.')
    query='''query($login:String!){ user(login:$login){ contributionsCollection{
      contributionCalendar{ weeks{ contributionDays{ date contributionCount contributionLevel } } }
    } } }'''
    request=urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps({'query':query,'variables':{'login':username}}).encode(),
        headers={'Authorization':'Bearer '+token,'Content-Type':'application/json',
                 'User-Agent':'duy-profile-art'})
    with urllib.request.urlopen(request,timeout=30) as response:
        result=json.load(response)
    if result.get('errors'):
        raise RuntimeError('GitHub did not return a contribution calendar.')
    return result['data']['user']['contributionsCollection']['contributionCalendar']['weeks'][-38:]


def tech_stack():
    tools = [
        ('Py', 'Python'), ('PT', 'PyTorch'), ('pd', 'pandas'), ('np', 'NumPy'),
        ('sk', 'scikit-learn'), ('HF', 'Hugging Face'), ('CV', 'OpenCV'), ('YO', 'YOLO'),
        ('AN', 'CVAT'), ('API', 'FastAPI'), ('AI', 'Gemini API'), ('Kt', 'Kotlin'),
        ('UI', 'Compose'), ('DB', 'SQLite'), ('git', 'Git'), ('nb', 'Jupyter'),
    ]
    colors = [LAVENDER, PINK, BLUE, MINT, YELLOW]
    im = Image.new('RGB', (1600, 472), CREAM)
    d = ImageDraw.Draw(im)
    block(d, (2, 2, 1597, 469), None, INK, 5)
    text(d, (44, 24), 'TOOLS IN MY WORKSHOP', 34, INK, mono=True)
    for index, (symbol, label) in enumerate(tools):
        col, row = index % 4, index // 4
        x, y = 44 + col * 384, 99 + row * 86
        color = colors[(row + col) % len(colors)]
        block(d, (x+5, y+5, x+359, y+71), INK)
        block(d, (x, y, x+354, y+66), color, INK, 3)
        block(d, (x+10, y+10, x+62, y+56), INK)
        symbol_font = font(22 if len(symbol)>2 else 26, mono=True)
        d.text((x+36, y+33), symbol, font=symbol_font, fill=CREAM, anchor='mm')
        text(d, (x+77, y+15), label, 29, INK, bold=True)
    im.save(ASSETS / 'tech-stack.png', optimize=True)


def activity():
    weeks=fetch_calendar()
    days=[day for week in weeks for day in week['contributionDays']]
    total=sum(day['contributionCount'] for day in days)
    active=sum(day['contributionCount']>0 for day in days)
    colors={'NONE':'#E9E0F4','FIRST_QUARTILE':'#A4DDD0','SECOND_QUARTILE':'#63BDA7',
            'THIRD_QUARTILE':'#8265D0','FOURTH_QUARTILE':'#CA528F'}
    im=Image.new('RGB',(1600,520),CREAM)
    d=ImageDraw.Draw(im)
    block(d,(2,2,1597,517),None,INK,5)
    block(d,(6,6,1593,20),LAVENDER)
    text(d,(52,43),'My contribution world',43,INK,bold=True)
    text(d,(54,110),f'{total:,} contributions · {active} active days · latest 38 weeks',26,INK)
    left,top,step,size=58,200,39,26
    last_month=None
    for col,week in enumerate(weeks):
        for day in week['contributionDays']:
            dt=date.fromisoformat(day['date'])
            row=(dt.weekday()+1)%7
            x,y=left+col*step,top+row*28
            block(d,(x,y,x+size,y+19),colors[day['contributionLevel']])
        first=week['contributionDays'][0]['date']
        if first[5:7]!=last_month:
            text(d,(left+col*step,162),first[:7],17,INK,mono=True)
            last_month=first[5:7]
    for i,color in enumerate(['#E9E0F4','#A4DDD0','#63BDA7','#8265D0','#CA528F']):
        block(d,(1255+i*45,105,1280+i*45,124),color)
    text(d,(1194,103),'Less',16,INK)
    text(d,(1485,103),'More',16,INK)
    # A custom explorer walks beneath the actual calendar, leaving the data intact.
    floor=Image.new('RGB',(400,24),CREAM)
    fd=ImageDraw.Draw(floor)
    block(fd,(12,20,387,23),INK)
    block(fd,(12,18,387,19),'#63BDA7')
    for x in range(15,386,13):
        block(fd,(x,22,x+5,23),'#8D71B3')
    im.paste(floor.resize((1600,96),Image.Resampling.NEAREST),(0,418))
    frames=[]
    for frame in range(48):
        current=im.copy()
        sprite=Image.new('RGBA',(22,35),(0,0,0,0))
        robot(ImageDraw.Draw(sprite),1,8,frame//5)
        sprite=sprite.resize((66,105),Image.Resampling.NEAREST)
        x=58+int(frame/47*1420)
        current.paste(sprite,(x,385),sprite)
        block(ImageDraw.Draw(current),(2,2,1597,517),None,INK,5)
        frames.append(current)
    frames[0].save(ASSETS/'activity.png',optimize=True)
    save_gif(frames,ASSETS/'activity.gif',140)
    print(f'Rendered {len(weeks)} actual weeks, {total} contributions and {len(frames)} frames.')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--activity-only',action='store_true')
    args=parser.parse_args()
    ASSETS.mkdir(exist_ok=True)
    if not args.activity_only:
        hero()
        tech_stack()
        card('recommender.png','Recommendation systems','Product Recommender','PYTORCH / FASTAPI / SQLITE','rank',LAVENDER,'#F0E5FF')
        card('vision.png','Computer vision','TransDetect-Vid','OPENCV / YOLO11n / STREAMLIT','vision',BLUE,'#DAF6FF')
        card('emotions.png','Natural language processing','GoEmotions','TRANSFORMERS / PYTORCH / GRADIO','emotion',PINK,'#FFE9F1')
        card('calories.png','AI application','AI Calories','KOTLIN / COMPOSE / GEMINI API','calories',YELLOW,'#FFF1D3')
    activity()
