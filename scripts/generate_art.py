"""Draw Duy's original arcade artwork and verified GitHub statistics."""

import argparse
from datetime import date, datetime, timedelta, timezone
import json
import math
import os
from pathlib import Path
import urllib.request

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
BG = '#151423'
INK = '#F9F0D6'
MUTED = '#C3BCD4'
GOLD = '#FFD45C'
CYAN = '#5CE5F7'
PINK = '#FF719C'
GREEN = '#A0ED99'
PURPLE = '#B69CFF'


def font(size, bold=False, mono=False):
    name = 'consolab.ttf' if mono else ('segoeuib.ttf' if bold else 'segoeui.ttf')
    fallback = 'DejaVuSansMono-Bold.ttf' if mono else ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
    for candidate in [Path('C:/Windows/Fonts') / name,
                      Path('/usr/share/fonts/truetype/dejavu') / fallback]:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    raise RuntimeError('Segoe UI or DejaVu Sans is required.')


def text(draw, xy, value, size=28, fill=INK, bold=False, mono=False):
    draw.text(xy, value, font=font(size, bold, mono), fill=fill)


def rect(draw, box, fill, outline=None, width=1):
    draw.rectangle(box, fill=fill, outline=outline, width=width)


def save_gif(frames, destination, duration=140):
    palette = frames[0].quantize(colors=192)
    frames = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    frames[0].save(destination, save_all=True, append_images=frames[1:],
                   duration=duration, loop=0, optimize=True, disposal=2)


def explorer(draw, x, y, pose=0, scale=1, accent=CYAN):
    """An original screen-faced arena explorer, drawn from rectangles."""
    def part(box, color):
        a,b,c,d = box
        rect(draw,(x+a*scale,y+b*scale,x+c*scale,y+d*scale),color)
    part((7,-4,8,-1),GOLD)
    part((2,0,16,11),'#090A14')
    part((3,1,15,10),accent)
    part((5,3,13,7),'#252744')
    part((6,4,7,5),INK)
    part((11,4,12,5),INK)
    part((4,12,14,23),'#090A14')
    part((5,12,13,21),accent)
    part((6,15,12,16),GOLD)
    part((0,13,3,19),'#090A14')
    part((1,14,2,17),accent)
    arm = 3 if pose%4==2 else 0
    part((15,12-arm,19,16-arm),accent)
    shift = pose%2
    part((4,24,8,29-shift),'#111329')
    part((11,23,15,28+shift),'#111329')
    part((3,29-shift,8,30-shift),accent)
    part((11,28+shift,16,29+shift),accent)


def arena(frame, width=400, height=160):
    im = Image.new('RGB',(width,height),'#20172D')
    d = ImageDraw.Draw(im)
    # Original dusk arena, with mountain silhouettes and an illuminated floor.
    rect(d,(0,55,width,130),'#302038')
    d.polygon([(0,118),(47,60),(85,108),(126,75),(186,125)],fill='#191B2C')
    d.polygon([(190,126),(247,64),(286,103),(337,50),(400,120)],fill='#212139')
    rect(d,(0,131,width,height),'#25263C')
    for x in range(-15,width,30):
        d.line((200,133,x,159),fill='#454057')
    for y in [138,147,159]:
        d.line((0,y,width,y),fill='#4A3D53')
    rect(d,(0,130,width,132),GOLD)
    for x in [263,378]:
        rect(d,(x,81,x+5,129),'#121426')
        rect(d,(x-2,77,x+7,83),'#55516D')
        flame = 2 if frame%8<4 else 0
        rect(d,(x,70-flame,x+4,76),GOLD)
        rect(d,(x+1,67-flame,x+3,72),PINK)
    for x,y in [(255,23),(287,40),(361,21),(388,53)]:
        rect(d,(x,y,x+1,y+1),GOLD)
    return im


def hero():
    frames=[]
    for frame in range(40):
        scene=arena(frame)
        d=ImageDraw.Draw(scene)
        # Tiny original fighters practice on the right side of the stage.
        bob=int(math.sin(frame/40*math.tau)*1.5)
        explorer(d,286,97+bob,frame//5,accent=CYAN)
        explorer(d,345,97-bob,(frame//5+2)%4,accent=PINK)
        if 12<=frame<28:
            orb_x=309+int((frame-12)/16*31)
            rect(d,(orb_x,108,orb_x+4,112),GOLD)
            rect(d,(orb_x+1,109,orb_x+2,110),INK)
        # Clear text field on the left, with a cabinet-style gold frame.
        rect(d,(6,6,239,152),'#171827')
        rect(d,(0,0,399,159),None,'#FFD45C',1)
        rect(d,(3,3,396,156),None,'#6F4C48',1)
        im=scene.resize((1600,640),Image.Resampling.NEAREST)
        dd=ImageDraw.Draw(im)
        text(dd,(53,38),'DUY / AI ARCADE',30,GOLD,mono=True)
        text(dd,(50,123),'Nguyễn Bảo Duy',90,INK,bold=True)
        text(dd,(57,254),'Artificial Intelligence · HUFLIT',33,CYAN,bold=True)
        text(dd,(57,324),'DATA',36,GOLD,mono=True)
        text(dd,(257,324),'NLP',36,PINK,mono=True)
        text(dd,(425,324),'COMPUTER VISION',36,CYAN,mono=True)
        rect(dd,(58,423,898,425),'#514559')
        text(dd,(58,460),'TP.HCM / REMOTE',26,GOLD,mono=True)
        text(dd,(58,514),'Open to part-time AI opportunities',26,INK)
        text(dd,(1060,73),'EXPERIMENT',22,CYAN,mono=True)
        text(dd,(1337,73),'EVALUATE',22,PINK,mono=True)
        for x,c in [(1060,CYAN),(1337,PINK)]:
            rect(dd,(x,111,x+204,121),'#151423',c,2)
            rect(dd,(x+4,115,x+195,117),c)
        frames.append(im)
    frames[0].save(ASSETS/'hero.png',optimize=True)
    save_gif(frames,ASSETS/'hero.gif',150)


def card(filename, category, title, stack, kind, accent):
    scene=Image.new('RGB',(200,100),BG)
    d=ImageDraw.Draw(scene)
    rect(d,(0,0,199,99),None,accent,1)
    rect(d,(3,3,196,96),None,'#514559',1)
    rect(d,(0,0,199,4),accent)
    if kind=='rank':
        for i,length in enumerate([128,96,61]):
            y=49+i*9
            rect(d,(14,y,184,y+4),'#353045')
            rect(d,(14,y,14+length,y+4),accent)
    elif kind=='energy':
        points=[(16,74),(35,64),(49,68),(68,48),(89,61),(106,49),(129,58),(152,40),(182,47)]
        d.line(points,fill=accent,width=2)
        for x,y in points:
            rect(d,(x-1,y-1,x+1,y+1),INK)
        d.line((16,80,184,80),fill='#514559')
    elif kind=='vision':
        for x,y,w,h,c in [(22,55,54,18,CYAN),(111,48,62,25,GOLD)]:
            rect(d,(x-4,y-4,x+w+4,y+h+4),None,accent)
            rect(d,(x,y,x+w,y+h),c)
            rect(d,(x+7,y+3,x+w-8,y+7),'#252744')
            for dx in [8,w-12]:
                rect(d,(x+dx,y+h-2,x+dx+6,y+h+3),'#090A14')
    elif kind=='emotion':
        for x,y,c in [(20,49,PINK),(80,57,PURPLE),(139,47,GOLD)]:
            rect(d,(x,y,x+40,y+20),c)
            rect(d,(x+7,y+20,x+11,y+25),c)
            rect(d,(x+9,y+7,x+12,y+10),BG)
            rect(d,(x+28,y+7,x+31,y+10),BG)
            d.line((x+16,y+14,x+24,y+14),fill=BG)
    else:
        rect(d,(20,46,66,79),None,accent,2)
        rect(d,(31,58,55,70),PINK)
        d.line((80,62,107,62),fill=GOLD,width=2)
        for y,length in [(48,61),(61,43),(74,54)]:
            rect(d,(120,y,120+length,y+4),accent)
    im=scene.resize((800,400),Image.Resampling.NEAREST)
    dd=ImageDraw.Draw(im)
    text(dd,(45,39),category.upper(),22,accent,mono=True)
    text(dd,(43,91),title,44,INK,bold=True)
    text(dd,(46,351),stack,21,accent,mono=True)
    im.save(ASSETS/filename,optimize=True)


def fetch_profile():
    username=os.environ.get('PROFILE_USERNAME','dzyuu1612')
    token=os.environ.get('GH_TOKEN')
    if not token:
        raise RuntimeError('GH_TOKEN is required for verified GitHub statistics.')
    query='''query($login:String!){user(login:$login){
      repositories(privacy:PUBLIC,ownerAffiliations:[OWNER]){totalCount}
      contributionsCollection{contributionCalendar{weeks{contributionDays{
        date contributionCount contributionLevel
      }}}}
    }}'''
    request=urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps({'query':query,'variables':{'login':username}}).encode(),
        headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'duy-profile-art'})
    with urllib.request.urlopen(request,timeout=30) as response:
        result=json.load(response)
    if result.get('errors'):
        raise RuntimeError('GitHub did not return the requested public profile data.')
    return result['data']['user']


DIGITS={
    '0':['111','101','101','101','111'], '1':['010','110','010','010','111'],
    '2':['111','001','111','100','111'], '3':['111','001','111','001','111'],
    '4':['101','101','111','001','001'], '5':['111','100','111','001','111'],
    '6':['111','100','111','101','111'], '7':['111','001','010','010','010'],
    '8':['111','101','111','101','111'], '9':['111','101','111','001','111'],
}


def pixel_number(draw, center_x, top, value, color, pixel=14):
    digits=str(value)
    width=(len(digits)*4-1)*pixel
    start=center_x-width//2
    for index,digit in enumerate(digits):
        for row,line in enumerate(DIGITS[digit]):
            for col,on in enumerate(line):
                if on=='1':
                    x=start+(index*4+col)*pixel
                    y=top+row*pixel
                    rect(draw,(x,y,x+pixel-2,y+pixel-2),color)


def statistics(profile):
    weeks=profile['contributionsCollection']['contributionCalendar']['weeks']
    days=[day for week in weeks for day in week['contributionDays']]
    counts={date.fromisoformat(day['date']):day['contributionCount'] for day in days}
    today=datetime.now(timezone.utc).date()
    cursor=today if counts.get(today,0)>0 else today-timedelta(days=1)
    current=0
    while counts.get(cursor,0)>0:
        current+=1
        cursor-=timedelta(days=1)
    longest=running=0
    for day in sorted(counts):
        running=running+1 if counts[day]>0 else 0
        longest=max(longest,running)
    total=sum(counts.values())
    im=Image.new('RGB',(1600,372),BG)
    d=ImageDraw.Draw(im)
    rect(d,(2,2,1597,369),None,GOLD,4)
    text(d,(45,25),'GITHUB STATS',29,GOLD,mono=True)
    text(d,(1133,31),f'UTC {today.isoformat()}',22,MUTED,mono=True)
    entries=[(total,'CONTRIBUTIONS','past 12 months',CYAN),
             (current,'CURRENT STREAK','days · through today or yesterday',GOLD),
             (longest,'LONGEST STREAK','days · within the past 12 months',PINK),
             (profile['repositories']['totalCount'],'PUBLIC REPOS','includes public forks',GREEN)]
    for index,(value,label,note,color) in enumerate(entries):
        left=30+index*390
        rect(d,(left,87,left+370,335),'#201F32','#514559',2)
        pixel_number(d,left+185,119,value,color)
        # Centre the labels without changing the readable text rendering helper.
        bounds=d.textbbox((0,0),label,font=font(25,mono=True))
        text(d,(left+(370-(bounds[2]-bounds[0]))//2,224),label,25,color,mono=True)
        bounds=d.textbbox((0,0),note,font=font(16))
        text(d,(left+(370-(bounds[2]-bounds[0]))//2,286),note,16,MUTED)
    im.save(ASSETS/'stats.png',optimize=True)
    print(f'Verified stats: {total} contributions, {current}-day current streak, {longest}-day longest streak.')


def activity(profile):
    weeks=profile['contributionsCollection']['contributionCalendar']['weeks'][-38:]
    colors={'NONE':'#30283F','FIRST_QUARTILE':'#366778','SECOND_QUARTILE':'#4EB5BE',
            'THIRD_QUARTILE':'#C078A8','FOURTH_QUARTILE':GOLD}
    im=Image.new('RGB',(1600,580),BG)
    d=ImageDraw.Draw(im)
    rect(d,(2,2,1597,577),None,GOLD,4)
    text(d,(53,33),'CONTRIBUTION ARENA',38,GOLD,mono=True)
    text(d,(55,94),'Actual GitHub activity · latest 38 weeks',26,MUTED)
    for i,color in enumerate(colors.values()):
        rect(d,(1270+i*43,100,1296+i*43,119),color)
    text(d,(1203,96),'Less',19,MUTED)
    text(d,(1495,96),'More',19,MUTED)
    left,top,step=58,187,39
    previous=None
    for column,week in enumerate(weeks):
        for day in week['contributionDays']:
            dt=date.fromisoformat(day['date'])
            row=(dt.weekday()+1)%7
            x,y=left+column*step,top+row*28
            rect(d,(x,y,x+26,y+19),colors[day['contributionLevel']])
        first=week['contributionDays'][0]['date']
        if first[5:7]!=previous:
            text(d,(left+column*step,147),first[:7],17,MUTED,mono=True)
            previous=first[5:7]
    # Arcade arena remains separate from the calendar so no data is obscured.
    frames=[]
    for frame in range(48):
        current=im.copy()
        scene=arena(frame,400,160).crop((0,82,400,160))
        sd=ImageDraw.Draw(scene)
        x=18+int(frame/47*140)
        explorer(sd,x,12,frame//6,accent=CYAN)
        explorer(sd,349,12,(frame//6+2)%4,accent=PINK)
        scene=scene.resize((1600,195),Image.Resampling.NEAREST)
        current.paste(scene,(0,383))
        rect(ImageDraw.Draw(current),(2,2,1597,577),None,GOLD,4)
        frames.append(current)
    frames[0].save(ASSETS/'activity.png',optimize=True)
    save_gif(frames,ASSETS/'activity.gif',150)
    print(f'Rendered original arena animation over {len(weeks)} actual contribution weeks.')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--activity-only',action='store_true')
    args=parser.parse_args()
    ASSETS.mkdir(exist_ok=True)
    if not args.activity_only:
        hero()
        card('energy.png','Data & forecasting','Energy Forecasting','PANDAS / SCIKIT-LEARN / NUMPY','energy',GOLD)
        card('recommender.png','Recommendation systems','Product Recommender','PYTORCH / FASTAPI / SQLITE','rank',PURPLE)
        card('vision.png','Computer vision','TransDetect-Vid','OPENCV / YOLO11n / CVAT','vision',CYAN)
        card('emotions.png','Natural language processing','GoEmotions','TRANSFORMERS / PYTORCH / GRADIO','emotion',PINK)
        card('calories.png','Android & AI API','AI Calories','KOTLIN / COMPOSE / GEMINI API','calories',GREEN)
    profile=fetch_profile()
    statistics(profile)
    activity(profile)
