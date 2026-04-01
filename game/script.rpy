default player_name = "你"

default selected_count = 0
default opt1_chosen = False
default opt2_chosen = False
default opt3_chosen = False
default opt4_chosen = False

define p = Character("旁白",who_color="#ffffffaa",what_prefix="“",what_suffix="”")
define player = Character("[player_name]",who_color="#FFFFE0",what_prefix="“",what_suffix="”")
define pl = Character("[player_name]",who_color="#FFFFE0",what_prefix="“",what_suffix="”")
define l = Character("泷奈",who_color="#ffcc00ff",what_prefix="“",what_suffix="”")
define b = Character("无敌暴龙战士",who_color="#3ed8ffff",what_prefix="“",what_suffix="”")
define h = Character("？？？",who_color="#FDF5E6")



define config.default_textshader = 'typewriter'

image longnai1 = "nailong1.png"
image longnai2 = "nailong1.png"
image longnai3 = "nailong1.png"
image longnai4 = "nailong1.png"
image longnai5 = "nailong2.png"
image longnai6 = "nailong2.png"
image longnai7 = "nailong2.png"
image longnai8 = "nailong2.png"
image longnai9 = "nailong2.png"

transform nai1:
    alpha 0.0                # 初始完全透明
    xalign 0.15
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.2
transform nai2:
    alpha 0.0                # 初始完全透明
    xalign 0.65
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.6
transform nai3:
    alpha 0.0                # 初始完全透明
    xalign 0.35
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.4
transform nai4:
    alpha 0.0                # 初始完全透明
    xalign 0.65
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.7
transform nai5:
    alpha 0.0                # 初始完全透明
    xalign 0.25
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.3
transform nai6:
    alpha 0.0                # 初始完全透明
    xalign 0.55
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.5
transform nai7:
    alpha 0.0                # 初始完全透明
    xalign 0.75
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.9
transform nai8:
    alpha 0.0                # 初始完全透明
    xalign 0.0
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.00
transform nai9:
    alpha 0.0                # 初始完全透明
    xalign 0.9
    yalign 1.0
    linear 0.2:
        alpha 1.0            # 秒内逐渐不透明
        xalign 1.0



#泷奈位置
image longnai 1:
    "longnai.png"
    zoom 1.1
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.5, -6.0)

image longnai 11:
    "longnai.png"
    zoom 1.1
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.7, -6.0)

image longnai 12:
    "longnai.png"
    zoom 1.1
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.3, -6.0)

image longnai 13:
    "longnai.png"
    zoom 1.1
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.6, -6.0)
    
image longnai 2:
    "longnai laugh.png"
    zoom 1.1
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.5, -6.0)
    
image longnai 21:
    "longnai laugh.png"
    zoom 1.3
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.6, 4.5)

image longnai 3:
    "little.png"
    zoom 0.28
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.7, 0.9)

image bule 1:
    "bule.png"
    zoom 0.28
    anchor (0.5, 0.5)
    #xalign 0.5   # 水平居中
    align(0.4, 0.9)
transform move5:
    xalign 0.4
    yalign 0.9               # 初始位置
    easeout 0.6:
        xalign 0.5
        yalign 0.9             # 秒内匀速移动


init python:
    config.layers = [ 'master', 'transient', 'screens', 'above_screen', 'settings', 'overlay' ]

image pangbai 1:
    "shuangyin.png"
    zoom (0.3 if renpy.variant("android") else 0.4)
    anchor (0.5, 0.5)
    align ( (1.0 if renpy.variant("android") else -0.0), (1.0 if renpy.variant("android") else 1.5) )

image pangbai 2:
    "gantan.png"
    zoom (0.28 if renpy.variant("android") else 0.4)
    xzoom -1
    anchor (0.5, 0.5)
    align ( (1.0 if renpy.variant("android") else -0.0), (1.0 if renpy.variant("android") else 1.5) )

image pangbai 3:
    "wenhao.png"
    zoom (0.3 if renpy.variant("android") else 0.4)
    anchor (0.5, 0.5)
    align ( (1.0 if renpy.variant("android") else -0.0), (1.0 if renpy.variant("android") else 1.5) )

image pangbai 4:
    "shenglue.png"
    zoom (0.3 if renpy.variant("android") else 0.4)
    xzoom -1
    anchor (0.5, 0.5)
    align ( (1.0 if renpy.variant("android") else -0.0), (1.0 if renpy.variant("android") else 1.5) )


# transform move6:
#     xzoom -1
#     xalign 0.5               # 初始位置
#     easeout 0.6:
#         xzoom 1
#         xalign 0.9             # 秒内匀速移动


transform zoom_in:
    # 初始状态：大小缩放到0（完全不可见），位置居中
    zoom 3.0
    xanchor 0.5 yanchor 0.5  # 锚点设为图片中心
    xpos 0.5 ypos 0.5        # 位置设为屏幕中心
    # 动画：在2秒内将缩放从0变为1（原大小）
    linear 3.0 zoom 1.0



#开屏动画move
transform move1:
    alpha 0.0                # 初始完全透明
    xalign 0.5
    yalign 1.0              # 初始位置：底部中央（y = 1.0 表示底部）
    linear 0.4:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.65             # 秒内匀速移动

transform move2:
    alpha 0.0                # 初始完全透明
    xalign 0.5
    yalign 0.8               # 初始位置
    linear 0.6:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.45
        yalign 0.6             # 秒内匀速移动

transform move3:
    alpha 0.0                # 初始完全透明
    xalign 0.7
    yalign 0.7               # 初始位置
    linear 0.6:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.85
        yalign 0.8             # 秒内匀速移动

transform move4:
    alpha 0.0                # 初始完全透明
    xalign 0.2
    yalign 0.1               # 初始位置
    linear 0.6:
        alpha 1.0            # 秒内逐渐不透明
        xalign 0.1
        yalign 0.1             # 秒内匀速移动




image black="#000"
image white="#fff"



screen centered_text(message):
    text message:
        size 40
        color "#ffffff"
        xalign 0.5
        yalign 0.5
        slow_cps 20

screen zhangjei_text(message):
    text message:
        size 50
        color "#ffffff"
        xalign 0.5
        yalign 0.5
        slow_cps 20

screen centered_text1(message):
    text message:
        size 40
        color "#181818"
        xalign 0.5
        yalign 0.5
        slow_cps 35


        

image tv_static:
    "wrong3.png" with Dissolve(0.1, alpha=True)
    0.1
    "wrong4.png" with Dissolve(0.1, alpha=True)
    0.1
    "wrong5.png" with Dissolve(0.1, alpha=True)
    0.1
    "wrong6.png" with Dissolve(0.1, alpha=True)
    0.1
    repeat

screen static_overlay():
    zorder 100  # 确保在最上层
    add "tv_static"




#开屏动画
screen warning():
    vbox:
        align (0.5, 0.5)
        frame:
            xpadding 3
            ypadding 2
            background Frame("#222222", 2, 2)
            vbox:
                spacing 10
                xfill True
                text "" xalign 0.5
                text "{size=*1.2}游玩提醒：{/size}" color "#ff4444" xalign 0.5
                text "" xalign 0.5
                text "本游戏绝对绝对绝对和任何现实事物没有关系！如有雷同纯属巧合！" color "#e8e8e8" xalign 0.5
                text "" xalign 0.5
                text "本游戏有非常多的逆天抽象内容，但其实真的有严肃剧情，请做好相关心理准备" color "#e8e8e8" xalign 0.5
                text "" xalign 0.5
                
                textbutton "确认":
                    xalign 0.5
                    action Return ()

screen health_notice():
    frame:
        background "#000000ff"  # 半透明黑色背景
        xfill True
        yfill True
        vbox:
            spacing 20
            align (0.5, 0.5)
            text "抵制不良游戏，拒绝盗版游戏。" size 40 color "#fff"
            text "注意自我保护，谨防受骗上当。" size 40 color "#fff"
            text "适度游戏益脑，沉迷游戏伤身。" size 40 color "#fff"
            text "合理安排时间，享受健康生活。" size 40 color "#fff"

screen left_decorations():
    zorder 100

    vbox:
        xalign 0.03          # 左侧对齐
        yalign 0.7          # 垂直居中（可根据需要改为 0.0 靠上等）
        spacing 40          # 图像间距
        xoffset 20          # 距离左边缘偏移量

        add "images/start.png"
        add "images/jixu.png"
        add "images/load.png"
        add "images/flow.png"
        add "images/shezhi.png"
        add "images/exit.png"






#千恋万花！！！！！！
label splashscreen:
    if persistent.skip_splash:
        return   # 直接进入主菜单/游戏
    else:
        $ random_number = renpy.random.randint(1, 13)
        call screen warning
        show screen health_notice
        with dissolve          # 屏幕出现时淡入
        $ renpy.pause(1.5, hard=True)
        hide screen health_notice
        with dissolve          # 屏幕消失时淡出
        play music "understar.mp3"
        scene background
        with dissolve
        if random_number == 1:
            play sound "nailong1.mp3" volume 1.2
        elif random_number == 2:
            play sound "nailong2.mp3" volume 1.2
        elif random_number == 3:
            play sound "nailong3.mp3"
        elif random_number == 4:
            play sound "nailong4.mp3"
        elif random_number == 5:
            play sound "nailong5.mp3"
        elif random_number == 6:
            play sound "nailong6.mp3" volume 1.2
        elif random_number == 7:
            play sound "nailong11.mp3" volume 1.2
        elif random_number == 8:
            play sound "nailong12.mp3" volume 1.2
        elif random_number == 9:
            play sound "nailong13.mp3" volume 1.2
        elif random_number == 10:
            play sound "nailong14.mp3" volume 1.2
        elif random_number == 12:
            play sound "nailong7.mp3"
        elif random_number == 13:
            play sound "nailong8.mp3"
        else:
            play sound "nailong15.mp3" volume 1.2
        show nai1 at move1
        $ renpy.pause(0.4, hard=True)
        show nai2 behind nai1 at move2
        $ renpy.pause(0.4, hard=True)
        show nai3 behind nai1 at move3
        $ renpy.pause(0.5, hard=True)
        show biaoti at move4
        $ renpy.pause(0.4, hard=True)
        show screen left_decorations
        with dissolve
        $ renpy.pause(0.5, hard=True)
        pause
        hide screen left_decorations
        $ renpy.music.set_pause(True, channel='music')
        scene zhanwei
        $ renpy.pause(0.1, hard=True)
        scene wrong
        $ renpy.pause(0.2, hard=True)
        scene zhanwei
        $ renpy.pause(0.1, hard=True)
        scene wrong2
        play sound "wrong2,wav" volume 0.75
        $ renpy.pause(0.2, hard=True)
        stop sound
        $ renpy.music.set_pause(False, channel='music')

        return



label start:
    stop music
    scene black
    show screen centered_text("谨以此作献给———{w=0.2} \n所有以自己的形式坚强活着的人们。")
    $ renpy.pause(2.5, hard=True)
    pause
    hide screen centered_text
    show screen zhangjei_text("序章{w=0.5}  就像摔倒的时候鼻子还砸中了地面一样无助")
    $ renpy.pause(2.5, hard=True)
    pause
    hide screen zhangjei_text
    play music "xuzhang.mp3" volume 0.9
    scene livingroom
    with dissolve
    p "啊……你来了……首先呢，你是谁呢？这很重要。"
    p "按照剧本来说，你是个前途黯淡的无业游民，在无助地刷着招聘软件。"
    p "当然，你的什么人设啊背景啊其实都不重要，重要的只有一个东西。"
    show phone1
    with Dissolve(1.0)
    "{color=#ffffffaa}旁{/color}{color=#3b3b3baa}白{/color}" "………"
    hide phone1
    with dissolve
    show phone0
    with dissolve
    show phone2
    with dissolve
    p "是不是太难为你了？"
    hide phone2
    with dissolve
    show phone3
    with dissolve
    p "至少一点不赚已经超过一大半的股民了。"
    hide phone3
    with dissolve
    show phone4
    with dissolve
    p "不如去研究鱼头朝向。"
    #
    scene livingroom
    with Dissolve(1.0)
    #
    p "但突然间，一个条件无比合适的岗位刷出来了，你欣喜地点开了———"
    show phone5
    with Dissolve(1.0)
    p "左括号，一位世界级巨星正悄然来到你的身边！！！"
    p "你将感受我们感受过的幸福！你将获得的快乐比{shader=wave:u__amplitude=3.0:u__frequency=1.5}{color=#6495ED}群星{/color}{/shader}更长久！即使到了宇宙化为尘埃的那一天，你仍将饱尝幸福…"
    p "那种能够接触偶像的{shader=wave:u__amplitude=3.0:u__frequency=1.5}幸福{/shader}！"
    p "现在就来报名，让更多人看到你未来将向TA展示的热情！{w=0.2}此招募长期有效，欢迎投递简历~括回。"
    p "我天呐，这能忍住不心动的？"
    p "生怕被人抢掉，在你能反应过来前，你的手指已经为你做了选择，光速点了提交简历。"
    hide phone0
    hide phone5
    with Dissolve(1.0)
    p "令你没想到的是，刚才投递的简历竟然瞬间被通过了，而且面试官直接一个电话call了过来。"
    player "等等，不对啊，这里压根没有写是哪位顶流明星啊？！"
    p "你接通了电话，也收到面试官发过来的图片："
    #背景：无条件宠溺泷奈宝宝支援团，配上逆天泷奈照，边上全是爱心
    show nai3
    with Dissolve(0.5)
    # p（出现立绘）
    pl "这是啥啊！？"
    hide nai3
    p "啊对的，所以我之前说‘当然，你的什么人设啊背景啊其实都不重要，重要的只有一个东西。’，说的就是你必须得爱我们家哥哥吧？"
    p "不然我相信你也不会那么重口味点进这个神秘游戏，不然这剧情也进行不下去啊。"
    play music "notherlove.mp3" volume 1.3
    player "……"
    player "蛤？"
    show pangbai 1 onlayer above_screen
    p "对不起啦~当着你的面打电话确实很奇怪！"
    hide pangbai 1 onlayer above_screen
    player "重点不是这个啊啊啊啊！{w}你是谁为啥出现在我家了！！！"
    show pangbai 2 onlayer above_screen
    p "我就是字面意思上的‘旁白’啊。"
    p "天呐，你还以为我们这是老套的有旁白的游戏吗？"
    p "下次记得别锁门了，我进来可费劲了。"
    p "得了得了赶紧回答我问题吧。"
    p "你，是不是真的喜欢我们泷奈！"
    hide pangbai 2 onlayer above_screen
    menu:
        "喜欢我们的泷奈吗？"
        "那我当然是最最最最最喜欢泷奈酱，才来到这里的！":
            jump ch01
        "我可以说……我应该不喜欢的……吧……":
            show pangbai 2 onlayer above_screen
            p "没事的！泷奈酱也会享受慢慢攻略傲娇的感受的，啊哈哈哈哈！"
            hide pangbai 2 onlayer above_screen
            player "？"
            player "那这个选项存在的意义是什么！"
            jump ch01

    return

label ch01:
    show pangbai 1 onlayer above_screen
    p "哦天哪，那我们可以借一步说话了。"
    show pangbai 4 onlayer above_screen
    with Dissolve(0.3)
    p "唉……那曹植只剩下六步了。"
    hide pangbai 2 onlayer above_screen
    player "再借两步吧，这样你九步诗人了。"
    show pangbai 2 onlayer above_screen
    p "如此伶俐的口舌，富氢氢氧根（{shader=jitter:2.5, 2.5}-OHHHHHH{/shader}），太棒了。"
    show pangbai 1 onlayer above_screen
    p "得了先告诉我下你的信息吧。"
    show pangbai 3 onlayer above_screen
    p "名字？"
    jump name
    return

label ch02:
    p "性别？"
    call sex from _call_sex
    show pangbai 3 onlayer above_screen
    p "x取向？"
    call xqx from _call_xqx
    show pangbai 3 onlayer above_screen
    p "爱好？"
    call habbit from _call_habbit
    show pangbai 2 onlayer above_screen
    p "哇天呐，太适合了！太有品味了！太上档次了！"
    hide pangbai 2 onlayer above_screen
    "{color=#FFFFE0}[player_name]{/color}" "（666还有{color=#d2d2d24d}滚木{/color}选项）"
    show pangbai 2 onlayer above_screen
    p "那那那那，如果你和泷奈酱独处，你会希望和他干什么？"
    hide pangbai 2 onlayer above_screen
    "{color=#FFFFE0}[player_name]{/color}" "（666这是我最后逃离的机会了，一定选个旁白不满意的）"
    call whatdo from _call_whatdo
    show pangbai 2 onlayer above_screen
    p "天呐，竟然做了这么充足的背景调研，你怎么知道泷奈酱喜欢这个！"
    hide pangbai 2 onlayer above_screen
    player "完蛋了。"
    show pangbai 1 onlayer above_screen
    with Dissolve(0.3)
    p "这也是伟大的教训吧。{w}有些时候生活看似给了你选择，但还不如没有选择。"
    hide pangbai 1 onlayer above_screen
    player "或者我直接关游戏吧，还来得及，{w=0.1}哈哈。"
    show pangbai 1 onlayer above_screen
    p "OK啊，没异议的话，我还是接着当旁白吧。"
    hide pangbai 1 onlayer above_screen
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    #（华丽转场特效，比如放标题）
    show flower at zoom_in
    $ renpy.pause(1.0, hard=True)
    p "就这样！随着你成为了『无条件宠溺泷奈宝宝支援团』的团长，这个美好的青春职场伤感温情霸总恋爱物语，就此开幕！"
    pl "不是你有听我说话吗！！！我可以拒绝吗……"

    jump ch1
    return



label ch1:
    stop music fadeout 1.0
    scene black
    show screen zhangjei_text("第一章{w=0.5}  千面男星也有始终如一之物吗？")
    $ renpy.pause(1.5, hard=True)
    pause
    hide screen zhangjei_text
    play music "walking.mp3"
    scene street2
    with Dissolve(1.0)
    show pangbai 1 onlayer above_screen
    with Dissolve(0.5)
    p "所以，我们可爱的[player_name]……"
    p "你！对我们的泷奈酱到底有多少了解！"
    menu:
        p "没事的，依旧是{color=#d2d2d24d}滚木{/color}选项，区别只是背景介绍是我说还是你来说。"
        "不了解":
            call ch11 from _call_ch11
        "很了解":
            call ch12 from _call_ch12
    scene home
    with Dissolve(0.5)
    show pangbai 1 onlayer above_screen
    with Dissolve(0.5)
    p "好吧，正好讲完了！我们也是来到了泷奈酱的家外面了，欧吼吼。"
    hide pangbai 1 onlayer above_screen
    player "等等，泷奈家？？"
    stop music fadeout 1.0
    player "我不是……额那什么名字很长的反正就是泷奈酱的应援团的团长吗！为什么是来他家？"
    play music "lifeful.mp3"
    show pangbai 1 onlayer above_screen
    p "诶呀诶呀，你可是本店的第3.1415926535897932384626433832795028841———{w=0.3}嗯对的我能背那么多位圆周率———{w=0.2}位顾客！"
    p "所以恭喜您，获得了只要朋友帮忙再砍一刀，就能从『无条件宠溺泷奈宝宝支援团』团长，擢升为『泷奈酱唯一私人贴身秘书』的幸运大奖！目前进度已满99%%！"
    hide pangbai 1 onlayer above_screen
    player "那！{w=0.2}我！{w=0.2}不！{w=0.2}砍！{w=0.2}了！"
    show pangbai 2 onlayer above_screen
    with Dissolve(0.2)
    p "唉唉唉，这么说就见外了啊，我难道算不上你朋友吗！"
    hide pangbai 2 onlayer above_screen
    player "啊啊啊啊啊啊啊，卑鄙啊！"
    player "但按照并夕夕第一定律，你砍完了也只有99.9%%！"
    show pangbai 2 onlayer above_screen
    p "那就换旁白2再砍一刀！"
    hide pangbai 2 onlayer above_screen
    player "只有99.99%%！"
    show pangbai 2 onlayer above_screen
    p "旁白n完成后就由旁白n+1砍下一刀！"
    hide pangbai 2 onlayer above_screen
    player "666还有数学归纳法。"
    player "但你们砍不完。"
    show pangbai 2 onlayer above_screen
    p "旁白n+1所花时间仅旁白n的0.5倍！"
    hide pangbai 2 onlayer above_screen
    player "666等比数列求和来支持了！"
    player "那那那那你们这是耍赖，就算再怎么逼近也始终比1小吧！"
    show pangbai 2 onlayer above_screen
    p "可你忘记了，实数本来就是磨去了等价类的有理数柯西列！"
    hide pangbai 2 onlayer above_screen
    player "这超纲了吧啊啊啊啊啊。"
    show pangbai 2 onlayer above_screen
    p "所以99.9%%,{w=0.2}99.99%%,{w=0.2}……,99.9……9%%,{w=0.2}……其作为一个有极限的数列，确实就等同于100%%！"
    p "啊哈哈哈！"
    show pangbai 4 onlayer above_screen
    p "好吧对不起我错了我讨论这么深入的数学没人听得懂。"
    hide pangbai 4 onlayer above_screen
    scene home
    with Dissolve(0.5)
    show pangbai 1 onlayer above_screen
    with Dissolve(0.3)
    p "就这样……我们的[player_name]战败了，带着娇羞的心情，看向了远处自己的未婚夫的房子……"
    hide pangbai 1 onlayer above_screen
    player "未婚夫在哪啊啊啊啊啊啊啊啊啊啊！"
    show pangbai 1 onlayer above_screen
    p "诶呀诶呀，按照霸总遇见秘书的套路剧情，最后不肯定会甜甜地在一起吗？"
    hide pangbai 1 onlayer above_screen
    #*画面出现一个大泷奈
    show nailong1
    with Dissolve(0.6)
    player "…………"
    player "不能是要我跟这玩意住一起吧！"
    pl "现！在！退！游！戏！还！来！得！及！"
    #*出现好几个大泷奈
    show longnai1 at nai1
    show longnai2 at nai2
    show longnai6 at nai3
    show longnai4 at nai4
    show longnai7 at nai5
    show longnai3 at nai6
    show longnai5 at nai7
    show longnai8 at nai8
    show longnai9 at nai9
    player "额，等等，怎么这么多大泷奈……"
    show pangbai 1 onlayer above_screen
    p "哦哦，不用担心，那些都不是本体啦，是没有意识的迷因分身，要多少有多少。"
    p "可我觉得这很腐化啊！这样的话大泷奈可以人手送一个，啊哈哈哈！"
    p "得了，更详细的之后再解释。你只需要知道泷奈的本体，只有唯一一个啦，人家现在就在前面等你呢。"
    hide pangbai 1 onlayer above_screen
    scene home
    with Dissolve(0.5)
    player "行吧，我倒要看看泷奈本龙是啥画风了。"
    player "一直听说他是千面男星来着，该不会是指他有很多不同画风的立绘吧！"
    show pangbai 4 onlayer above_screen
    p "这倒不是……千面男星是指他在那些二创视频里面的形象千奇百怪。"
    show pangbai 1 onlayer above_screen
    p "我们整个游戏制作组只有一个画师，就算想要也很难有画风不一样的立绘啦~"
    hide pangbai 1 onlayer above_screen
    player "能不能不要再玩这种巨烂巨水的毫无意义的meta了啊！"
    show pangbai 1 onlayer above_screen
    p "咳咳。"
    hide pangbai 1 onlayer above_screen
    p "旁白，{size=*0.78}冒号，{/size}于是，我们怀着激动的心情下了车……"
    player "也别兼职旁白了，我真求你了。"
    stop music fadeout 1.0
    scene street1
    with dissolve
    p "‘诶呀，时间要来不及了！’旁白酱如是想着。{w=0.2}于是旁白酱提议道，‘那么午饭就吃面包吧。’"
    play music "bulesky.mp3" volume 1.0
    player "不是，这面包什么时候叼在我嘴里的？？？这种日式校园动漫的转角又是闹哪样啊！"
    #背景变成转角

    player "行吧我已经知道我的命运是啥了。"
    p "由于经费有限，我们这里做不完演出喵。所以就由我念一下设计稿吧。"
    p "场景，{size=*0.78}冒号，{w=0.1}{/size}中午的街道，阳光明媚。"
    p "画面，{size=*0.78}冒号，{/size}旁白酱拉着[player_name]，叼着面包，两人书包晃悠悠地挂在肩上，满脸焦急地奔跑。"
    player "啊，行吧，我现在应该需要说："
    player "{size=*0.78}反物质左双引号，左括号，{/size}心理，{size=*0.78}右括号，{/size}完蛋了完蛋了！闹钟为什么没响！今天可是开学第一天啊！{size=*0.78}反物质右双引号{/size}"
    p "镜头，{size=*0.78}冒号，{/size}{w=0.1}[player_name]飞速冲过斑马线，裙角飞扬。"
    player "为什么是穿着裙子啊啊啊啊啊！默认我是校园漫女主了吗！"
    player "欧米茄，我就必须穿裙子吗？我觉得你这是在定义我的性别。"
    p "画面，{size=*0.78}冒号，{/size}十字路口拐角，视线被墙挡住。"
    p "下一句台词应该是："
    p "[player_name]，{size=*0.78}冒号，左括号，{/size}嘴里含着面包，含糊不清，{size=*0.78}右括号，{/size}让一让让一让———"
    player "再下一个是不是该这样？"
    play sound "dashing.mp3"
    player "音效，{size=*0.78}冒号，{/size}急促的脚步声和心跳声。"
    p "对的。画面，{size=*0.78}冒号，{/size}转过拐角的瞬间，一个黄色的柔软身影突然出现"
    $ renpy.music.set_pause(True, channel='music')
    play sound "short_bomb.mp3"
    p "然后这里理论上得有个CG触发———撞满怀的画面。"
    #
    play sound "dice.mp3" volume 2.0
    p "由于我的幸运鉴定是大失败，而[player_name]您的幸运鉴定是*大成功*！{w=0.2}所以，我没有被泷奈酱撞到。而是[player_name]您幸运地撞上了！"
    player "幸运在哪？"
    p "对[player_name]来说，这一瞬间发生了太多事。"
    p "面包从嘴里飞出去。"
    p "书包散开，课本哗啦啦落地。"
    p "两人四目相对，世界静止。"
    p "特写，{size=*0.78}冒号，{/size}在[player_name]面前的男龙的脸，逆光，一下子看不清表情。"
    #（出现灰色的泷奈立绘）
    show longnai dark
    with dissolve
    play sound "heart.wav" volume 1.0
    p "特写，而[player_name]瞪大了眼睛，脸瞬间通红，因为他逐渐看清了面前之人的表情———"
    #泷奈立绘颜色变正常
    
    show longnai 1
    with Dissolve(0.8)
    play sound "heart.wav" volume 1.5
    player "啊……啊？啊！！！"
    play sound "heart.wav" volume 2.0
    p "音效，{size=*0.78}冒号，{/size}哦！心跳声咚——咚——咚——，越来越大！"
    l "{size=*0.78}左括号，{/size}伸手接住掉落的面包，低头看你，{size=*0.78}右括号{/size}。\n{w}‘诶呀，好不小心，……没事吧？’"
    $ renpy.music.set_pause(False, channel='music')
    p "画面，{size=*0.78}冒号，{/size}樱花飘过，落在两人之间。"
    call ch13 from _call_ch13
    p "于是我们的[player_name]，{size=*0.78}左括号，{/size}僵在原地，大脑一片空白，{size=*0.78}右括号。{/size}"
    p "最后才说到，{size=*0.78}冒号，{w=0.1}很多省略号，{/size}{w=0.1}没、{w=0.1}没事。"
    p "最后，由旁白替主角说出心声：这就是我和他的，最老套也最难忘的相遇。"
    player "心声在哪……"
    scene black
    with Dissolve(1.0)
    ###

    ###
    play music "dailylife.mp3"
    scene room
    with dissolve
    show longnai 1
    with Dissolve(0.8)
    player "如果抛开我们刚刚花了191秒，才穿越了泷奈豪宅的9180米宽的客厅，其实这是很正常的展开。"
    player "至少在我饿死前也是吃上饭了。我们三个人坐进了一个四人桌。"
    player "抛开不知为何食物上了四份，以及我吃的东西是：三不沾、三黄鸡、咖喱饭、芒果糯米和黄桃罐头————{w=0.2}全做成了泷奈造型以外，真挺正常的。"
    player "但我此刻注意力确实完全放在了泷奈身上……他和那些大笑泷奈的区别，堪比哪吒和哪吒的区别。"
    l "诶呀……如你所见，我就是泷奈的本体。{w=0.1}很感谢你愿意来这里陪我！"
    show pangbai 1 onlayer above_screen
    p "旁白，{size=*0.78}冒号，左括号，{/size}内心，{size=*0.78}右括号，{/size}{w=0.2}怎么就默认我真会陪你了，我没有愿意过好吗……"
    hide pangbai 1 onlayer above_screen
    player "不要擅自解读我的想法啊啊啊！"
    l "诶呀，无所谓的打岔之后再说了。"
    l "我想先解释下现在是什么情况，毕竟你应该很懵逼。{w}刚刚发生了很多逆天抽象的剧情，对吧？"
    player "原来你也知道啊！来见你的路上我快死了！"
    l "其实我也不想这样的……但抽象的侵蚀是大势所趋，我干预不了。"
    player "啊？"
    l "比较关键的一点是，你知道什么是迷因吗？和基因相对的概念。"
    show pangbai 2 onlayer above_screen
    show longnai 1
    menu:
        p "竟然是一以贯之的{color=#d2d2d24d}滚木{/color}选项吗，区别只是背景介绍是泷奈酱说还是你来说。"
        "不了解":
            hide pangbai 2 onlayer above_screen
            call ch14 from _call_ch14
        "很了解":
            hide pangbai 2 onlayer above_screen
            call ch15 from _call_ch15
    l "所以说我们迷因生物的很多特点，跟你们这些真实存在的人是不一样的……拜托你多加包容了。"
    l "这解释起来并不简单，可以之后聊，毕竟你有很多时间慢慢了解我嘛。"
    call ch16 from _call_ch16
    #（我还是分割线哦）

    scene black
    with Dissolve(1.0)
    show pangbai 1 onlayer above_screen
    p "OK啊，依旧是我这个旁白介绍下发生了什么。"
    p "由于我们的文手他现在懒得写了，所以说呢，这段剧情他打算跳过一些不重要的东西。"
    hide pangbai 1 onlayer above_screen
    scene room
    with Dissolve(0.5)
    show longnai 1
    with Dissolve(0.8)
    show pangbai 1 onlayer above_screen
    p "反正呢，这几天你跟泷奈生活在一起，倒也没什么很特别的事发生，你就像真正的秘书一样。"
    show longnai 11
    with Dissolve(0.3)
    p "泷奈的生活异常的规律，他基本上醒来的时候就在运营账号和关注二创内容热度，剩下的时间捣鼓自己的电脑，还神神秘秘地不给你看。他也没有什么社交，就一直宅在家里。"
    show longnai 12
    with Dissolve(0.3)
    p "你帮他一起忙这些内容，甚至渐渐熟悉了起来。虽然你跟他认识的方式很诡异，但是你已经有点把他当正常朋友一样对待了。"
    #（我还是分割线哦）
    show longnai 1
    with Dissolve(0.3)
    hide pangbai 1 onlayer above_screen
    l "这几天真是辛苦你了，帮我分担工作上的压力，还陪我聊天~你来之前就只有旁白和我，真的要闷死了。你做得很好啦。"
    show pangbai 1 onlayer above_screen
    p "旁白，{size=*0.78}冒号，左括号{/size}……"
    hide pangbai 1 onlayer above_screen
    player "停停停，我把我想法直接说出来还不行嘛，师傅别念了。"
    player "我刚刚在想：‘真希望你告诉我这不是泷奈……还是很难将眼前的泷奈和网上那坨东西联想在一起。’"
    l "没办法啦，大家更喜欢那样的大泷奈，怎么办呢？"
    l "当时还在动画里的时候，我就希望能带给观众快乐。如今的话，虽然是以这种形式吧，但某种意义上也做到了带给观众快乐，不是吗？"
    l "其实大家做的大部分二创都还算有意思的啦！我当然也能理解大家喜欢玩那样的好笑的梗。{w}就是有一些个别的……确实稍微有那么点猎奇了……"
    player "这说得很委婉了……"
    show pangbai 1 onlayer above_screen
    p "好啦，泷奈酱，心情好一点哦。至少我和[player_name]都认识的是真正的你呀。"
    hide pangbai 1 onlayer above_screen
    player "我也算是明白了，哪怕再喜欢的东西变成工作了，都会不喜欢的。"
    player "偶尔刷到一些这种牛鬼蛇神泷奈视频，我可能还挺喜欢的。但是天天看我真的快受不了了，就没有一点正常的吗？？？"
    l "其实我也没有那么讨厌啦，毕竟在大家创造中，我能经历那么多不同的事情。而且其中不乏有一些甚至充满教育意义的二创，不是吗？"
    player "别到时候哪天反串黑真黑出感情了，真的给大泷奈做正经二创了。"
    show pangbai 4 onlayer above_screen
    p "万一真会有呢？"
    hide pangbai 4 onlayer above_screen
    #（我依旧是分割线哦）
    scene black
    with Dissolve(0.3)
    scene room
    with Dissolve(0.5)
    show longnai 13
    with Dissolve(0.8)
    l "太好了！我们的热度超过哈基米了！这个月稳了！"
    show pangbai 2 onlayer above_screen
    p "是大家的功劳，必须庆祝一下！"
    hide pangbai 2 onlayer above_screen
    player "所以为什么我们准备了那么多椅子？"
    show pangbai 1 onlayer above_screen
    p "庆祝的话，那当然要多叫点人啊，所以我把{color=#d2d2d24d}棍母{/color}和{color=#d2d2d24d}滚木{/color}和{shader=jitter:2.5, 2.5}口口{/shader}和{shader=jitter:2.5, 2.5}■■{/shader}都请来了！"
    hide pangbai 1 onlayer above_screen
    player "……"
    player "和和和都是谁？"
    play sound "laugh1.mp3"
    show longnai 21
    with Dissolve(0.4)
    l "……{nw=0.1}"
    show longnai 13
    with Dissolve(0.4)
    #（开始蓄力）
    player "……？"
    show pangbai 4 onlayer above_screen
    p "额……正常现象，做好点准备。"
    hide pangbai 4 onlayer above_screen
    #（分割线）
    play sound "laugh.mp3" volume 0.6
    show longnai 21
    with Dissolve(0.4)
    show pangbai 1 onlayer above_screen
    p "好啦好啦，我们先离开会儿，让泷奈自己呆一会儿吧。"
    hide pangbai 1 onlayer above_screen
    stop sound fadeout 1.0
    scene black
    with Dissolve(1.0)
    scene room1
    with Dissolve(0.5)
    player "嗯……所以刚刚怎么了？"
    show pangbai 4 onlayer above_screen
    p "迷因生物的通病吧。你记得的吧？泷奈是会受到那些二创反作用的，甚至说那些二创才决定了它是什么……"
    hide pangbai 4 onlayer above_screen
    player "啊！难怪他刚刚会那样……"
    show pangbai 1 onlayer above_screen
    p "他要坚持平时正常的形象很不容易，所以我平时也在尽量让他开心起来。"
    show pangbai 4 onlayer above_screen
    p "算是帮我了，行吧？到时候讲点好听的话哄哄泷奈。"
    hide pangbai 4 onlayer above_screen
    scene black
    with Dissolve(0.5)
    scene room
    with Dissolve(0.5)
    show pangbai 1 onlayer above_screen
    p "冒号，十分钟后。"
    hide pangbai 1 onlayer above_screen
    player "能不能不要再有这种很破坏氛围的兼职旁白了……"
    show pangbai 4 onlayer above_screen
    p "好吧，我后续找个真旁白来帮忙，我错了。"
    show pangbai 1 onlayer above_screen
    p "我们进来啦，泷奈。"
    show longnai 1
    with Dissolve(0.4)
    show pangbai 1 onlayer above_screen
    p "泷奈酱，现在应该好一点了吧？"
    hide pangbai 1 onlayer above_screen
    l "……"
    show pangbai 1 onlayer above_screen
    p "没事的啦，我跟[player_name]解释清楚了，[player_name]肯定不会在意的对吧?"
    hide pangbai 1 onlayer above_screen
    "（旁白默默地向你示意）"
    player "没事的呀！泷奈……"
    player "既然我都来到这了，那么肯定是怎么样的泷奈我都愿意见到呀。"
    l "诶？"
    player "而且你那么快就把自己状态调整好了！也很厉害，不是吗？"
    l "哇啊啊！！"
    player "诶。这是？"
    show red :
        align (0.475, 0.179)
        zoom 1.25
        #rotate -15
    with Dissolve(0.6)
    "{color=#ffcc00ff}泷奈{/color}" "“……”（害羞）"
    l "谢谢你……[player_name]……"
    scene black
    with Dissolve(0.5)
    "……"
    scene room1
    with Dissolve(0.5)
    #（分割线）
    player "不管刚刚我说的话有没有违心，至少目前泷奈的状况好起来了。"
    player "你比我想的靠谱好多诶，旁白。你很清楚怎么帮助到泷奈……"
    show pangbai 1 onlayer above_screen
    p "哈哈，迷因生物helps迷因生物。"
    hide pangbai 1 onlayer above_screen
    player "……"
    player "哎，那感觉其实要我也没啥用呀。"
    player "本质上，你已经照顾泷奈得够好了，你一直陪伴着他。我做的事儿也不多……要我来这边干啥呢？"
    show pangbai 1 onlayer above_screen
    p "别这么想嘛。"
    p "我想要你来，肯定是有原因的，对不对？而且你能愿意，我已经很开心了。"
    show pangbai 2 onlayer above_screen
    p "我有个想法诶，就是明天就是周末了嘛，我想让泷奈难得的放点假。"
    p "你要是觉得可以的话，我就让他带你一起去海边玩玩，正好放松一下心情！"
    hide pangbai 2 onlayer above_screen
    player "诶？这种充满了嘎啦给木套路的剧情……吗……"
    player "不是，这就已经好感度满了，要进恋爱线了？？？"
    show pangbai 2 onlayer above_screen
    p "我天呐，难道你真的想让文手写详细描写一堆你和泷奈的日常生活，来铺垫感情发展？"
    p "让我们相信人类的脑补能力吧！"
    hide pangbai 2 onlayer above_screen
    player "而且你也没有正面解释清楚我的问题吧！为什么会需要我……"
    show pangbai 1 onlayer above_screen
    p "问题什么的，后面总会解决的嘛。要是没解决，就是作者挖坑忘记填了。"
    p "好了好了，篇幅到了，该进下一章了。"
    p "帮我把东西搬一搬，我要开始放下一章的标题了。"
    hide pangbai 1 onlayer above_screen
    player "那，这标题的‘始终如一之物’是什么？你也没告诉我啊！{w=0.2}喂！"
    stop music fadeout 1.0
    "就这样，这个带着未知谜团的，美好的青春职场伤感温情霸总恋爱物语，还添上了一丝悬疑的氛围。"
    "我们的主人公又会跟泷奈发生怎样的美好的爱情故事呢？这个爱情故事背后是不是又藏着什么残忍的真相呢？我们的[player_name]就此翻开了新的篇章！"
    player "不是哥们！这么逆天的东西！你真的让真旁白来念啊！！不要擅自揣测我的想法啊———"
    jump ch20

    return