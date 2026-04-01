label ch30:
    stop music fadeout 0.5
    scene black
    show screen zhangjei_text("第三章{w=0.5}  即使丑陋不堪，踏入修罗之道，也仍存续至今的理由")
    $ renpy.pause(1.5, hard=True)
    pause
    hide screen zhangjei_text
    play music "lookaway.mp3"
    scene room
    with Dissolve(1.0)
    show longnai 13
    with Dissolve(0.8)
    show pangbai 1 onlayer above_screen
    p "OK啊……按照原定计划，你应该是在日常生活中逐渐发现了异常，然后寻找到了真相。"
    show pangbai 4 onlayer above_screen
    p "但现在泷奈都快似了，所以也没时间给我们按照原定剧本演了。我直接选项给你吧……"
    hide pangbai 4 onlayer above_screen
    call ch31 from _call_ch31
    show pangbai 4 onlayer above_screen
    p "哎，果然是好多问题啊，少了一个就没法完全了解泷奈的过去。"
    show pangbai 1 onlayer above_screen
    p "我来想想怎么说吧！"
    hide pangbai 1 onlayer above_screen
    l "没事的，我还是……得自己面对这些……不能永远靠旁白你担起责任……"
    l "当年啊，懵懂的主创带着他的团队，想要创作一个单纯的、美好的动画片，可以带给大家欢乐和美好……"
    l "初出茅庐的他，野心却很旺盛——或者说充满了理想主义。他相信动画是一种艺术，可以靠着最简单的表达形式传递真善美，兼顾内容的深度和传播的广度。"
    l "主创带着充盈的情感，灌注进了动画，创造了我这个角色……我对他而言就如同是他血肉的一部分。"
    l "这也是为什么我能有如此强烈的自我意识……我也继承了他的倔强和理想主义。"
    l "他做的前几集质量非常高，他认真构思了剧情，兼顾了童趣和教育意义……"
    l "可现实是残酷的，他创作动画实在太晚了，已经错过了黄金时期。他的动画被前辈的光芒盖住，所以根本火不起来。"
    l "虽然作为初出茅庐的作品，这结果其实已经不错了，甚至还能勉强让动画团队维持下去，但他无疑是悲伤的，包括我也是……"
    l "我们都知道，我们想要做的事情太艰巨了，所以我们必须对自己以最高的要求，否则我们永远也无法做出一个足够伟大的作品。"
    l "我们永远也满足不了。这是我们的特点，我们的本质，但也是我们痛苦的来源……"
    #（回忆）
    scene black
    with dissolve
    "{color=#F5F5F5}团队{/color}" "“我的天呐，主创大人，你往儿童动画片里加那么有深度的东西干嘛？市场反馈又不会因此更好。”"
    "{color=#F5F5F5}团队{/color}" "“而且这种东西又不能量产。你拼了命也只能想出几集的剧情。”"
    "{color=#F5F5F5}团队{/color}" "“是，你的动画收获了很少数的几个真爱粉，但是利润在哪儿呢？我们需要更多的利润，需要稳定可量产的内容。不然我们要怎么做长线动画？”"
    "主创" "“……”"
    scene sand
    with Dissolve(0.5)
    show longnai 3
    with Dissolve(0.5)
    show bule 1
    with Dissolve(0.5)
    b "泷奈泷奈！你说我们会拍一辈子动画片吗？"
    l "哎，我们的动画片播放量远远比不上那些前辈。"
    b "泷奈！在问你问题呢，不要拿这么悲观的话回我嘛！"
    b "要乐观点嘛！作为初出茅庐的我们，能有现在的播放量也很不错了！"
    l "嗯……"
    b "答应我好不好？我们一起努力，我们要拍一辈子的动画片！"
    l "谢谢你安慰我……"
    b "诶呀！这么疏远干嘛！而且不是安慰！我是真这么觉得的！"
    b "我们一起来喊个口号怎么样？我们要一起做出最怎么样的动画片？"
    l "嗯！"
    "{color=#3ed8ffff}无敌暴龙战士{/color}{color=#fff}&{/color}{color=#ffcc00ff}泷奈{/color}" "{color=#3ed8ffff}我们要一起做出——{/color}{color=#fff}\n{color=#ffcc00ff}我们要一起做出——{/color}"
    "{color=#3ed8ffff}无敌暴龙战士{/color}{color=#fff}&{/color}{color=#ffcc00ff}泷奈{/color}" "{color=#3ed8ffff}最火的、能赚最多钱的动画！{/color}{color=#fff}\n{color=#ffcc00ff}剧情最好的、质量最棒的动画！{/color}"
    b "……"
    l "……"
    l "诶？"
    #（转场）
    scene black
    with Dissolve(1.0)
    "主创" "“泷奈，你会不会和我一样孤独啊……哈哈……”"
    "主创" "“我已经沦落到只能夜深人静的时候跟你聊天了吗……我的泷奈……”"
    "主创" "“我希望你永远单纯美好，永远快乐幸福，然后将这份美好传递给大家……”"
    "主创" "“没关系的……等我先撑过这段时间，然后我会拔高动画质量的。我会在动画片里加入更多小伙伴，尤其是和你一样寄托着我的理想的小伙伴来陪你……”"
    "主创" "“我们不会孤独的，我的泷奈宝宝……”"
    scene room
    with dissolve
    show longnai 13
    with Dissolve(0.5)
    l "可压垮我们的最后一根稻草，是短视频时代的来袭。动画片的收入就此腰斩。"
    l "在创作团队中，主创逐渐边缘化了。别的创作成员开始思考怎样能获得更高的利润。于是他们开始接管剧集，加入了流行的梗试图制造爆点……"
    l "正因如此，泷奈动画质量严重下滑了，顺带着让网友开始玩我的黑梗……"
    l "主创没有那么坚强……他已经看出了一切无法挽回。于是他选择了诀别，就此退出了动画制作团队。"
    l "但他不知道的是，他也不小心抛下了我这个孤独的迷因生物……没有了他的创作，动画片里再也没能出现能理解我的小伙伴……甚至连动画片本身都快保不住了……"
    l "伴随着泷奈鬼畜二创的爆火，在无人在意的角落，泷奈动画宣布停播。"
    #（回忆）
    scene sand
    with dissolve
    show longnai 3
    with Dissolve(0.5)
    show bule 1
    with Dissolve(0.5)
    l "无敌暴龙战士……我们就此，再见吧。我们不是一路人。我已经和大家，和原版泷奈动画，切割了……"
    b "哈哈哈哈哈，泷奈，你就这么走了？"
    show bule 1 at move5
    b "你可是成为网红了，短时间不用担心自己会消亡。"
    b "{shader=jitter:1.5, 1.5}结果你就这么直接抛下了我！抛下了动画里的所有人！我呸！我到死都瞧不起你！你个见利忘义的东西！{/shader} "
    b "{shader=jitter:1.5, 1.5}我诅咒你……就算你活下来了，也永远被困在网络烂梗里！像你这样自私的、背信弃义的人，永远也不会幸福的！{/shader}"
    scene black
    with dissolve
    "……"
    #####################
    scene room
    with dissolve
    show longnai 13
    with Dissolve(0.8)
    l "我其实很想向他解释出全部的真相……我做出那样的决定我比他还要痛苦……但我终究还是说不出口，解释起来太复杂太痛苦，我已经决定背负一切。我不想徒增他的悲伤。"
    l "毕竟这世界上大部分迷因都只是诞生了一时，然后便消失了。迷因的价值不能因为其存在的时间判定。"
    l "有些时候，选择继续存在下去，并不比选择就此消散容易……"
    show pangbai 1 onlayer above_screen
    p "所以我真的很敬佩你呀！泷奈……我可是一直看着你坚持到了今天……我知道你的痛苦，知道你的理想……无论你能不能做到，我都会永远追随你的……"
    show pangbai 4 onlayer above_screen
    p "当年啊，无人在意的我——原版动画的旁白，就快消散了。是泷奈把我带走了，靠着他的意愿，我才存续至今……"
    p "但也因此，我完全成了他的私人旁白，我的存在只有他知道……"
    show pangbai 1 onlayer above_screen
    p "当然，还有进入了这个游戏的玩家您。毕竟您是我们迷因的上位观察者，只要您脑海里存在着我们的概念，也只有您脑海里存在着我们的概念，我们迷因才活着……"
    hide pangbai 1 onlayer above_screen
    l "呜呜呜呜呜呜呜……"
    pl "还好……还有理解你的旁白……不是吗……"
    l "……"
    l "……"
    l "哈哈……不是的……哈哈……"
    l "真相可能比你想象的更可笑一点。你知道吗？"
    l "我问你个问题吧，对于人物而言，旁白的作用是？"
    call ch32 from _call_ch32
    l "只要这是你的真心话，谢谢你……谢谢你选择继续了解我的故事。"
    l "啊……时间不多了……我在尽力保持着正经，但很快抽象的内容就会摧毁我，也摧毁这个游戏……我先抓紧继续讲完吧。"
    l "我当年到底为何要和无敌暴龙战士，还有我的别的朋友，还有整个动画切割呢……"
    show pangbai 1 onlayer above_screen
    p "那是因为，虽然泷奈是个单纯天真的性格，但他也知道现实的全部规则。"
    hide pangbai 1 onlayer above_screen
    l "结果导向的现实，不会记住碌碌无名的主创……这怪不了任何人。"
    l "就算主创背负着灼热的理想的煎熬，就算他尽了全力，又如何？运气不好，他就是没有遇上机会。他没能被世界看见。"
    l "更别提后来短视频在席卷世界……"
    hide pangbai 4 onlayer above_screen
    p "兼顾内容深度和传播广度的作品，实在是太难了……这根本做不到，也怪不了任何人……"
    hide pangbai 4 onlayer above_screen
    l "我想找回主创，我想他继续鼓起勇气去写他相信的美好的内容，我希望他笔下会给我带来能理解我的朋友……"
    l "可我只是个迷因生物，我只能被动等待有人来和我交互，我没法真的到现实世界去寻找他……"
    show pangbai 2 onlayer above_screen
    p "但我知道的，我们的泷奈是不会轻易放弃的。"
    hide pangbai 2 onlayer above_screen
    l "是的，就像无敌暴龙战士所言：我靠着网络烂梗才活了下来。但这也是我要和他切割的原因……"
    show pangbai 1 onlayer above_screen
    p "泷奈想保护他……"
    hide pangbai 1 onlayer above_screen
    l "无论如何，只有存在下去，才可以谈论未来。所以我必须要坚持自己，我必须要不择手段地活下去……这是迷因生物的宿命……"
    show pangbai 1 onlayer above_screen
    p "我们有了一个计划，但这个计划需要泷奈走向炼狱……"
    p "于是泷奈将一切的情感都寄托在了我身上……他选择了斩断所有羁绊……就此和往事诀别，孑然一身……只为了不拖累任何人……"
    hide pangbai 1 onlayer above_screen
    l "是的……一旦网上泷奈烂梗的热度消退，我还是会死亡……在流量低迷的那段时间，为了我自己的存续……"
    show pangbai 1 onlayer above_screen
    p "是我们亲手向网上暗中投放了那万恶之源——大泷奈的第一个二创……"
    hide pangbai 1 onlayer above_screen
    pl "啊！竟然是你们……亲手……"
    l "是的……不出我们所料……我拥有了空前的黑流量……"
    show pangbai 4 onlayer above_screen
    p "这也是为什么我们一直在运营账号和关注二创内容热度……这是个一旦开始就没法回头的绝路，我们不能让热度消退，我们必须维持这可怕的流量巨兽……"
    hide pangbai 1 onlayer above_screen
    l "还真像无敌暴龙战士说的那样呢，我永远都困在网络烂梗里了，或许一辈子都无法翻身了……"
    show pangbai 1 onlayer above_screen
    p "就是这样的残忍。必须先存续下去，然后再考虑理想。"
    l "哪怕代价是我必须亲眼见证甚至助长那些大泷奈二创，那么的逆天，那么的丑陋……哪怕此刻的这个我，我最真实的本体意识，将要受到抽象文化的反噬而崩溃……"
    p "泷奈也一定要……"
    hide pangbai 1 onlayer above_screen
    l "我也一定要……"
    l "活下去啊啊啊啊……"
    show cry :
        align (0.55, 0.12)
        zoom 1.25
        rotate -15
    with Dissolve(0.8)
    "泷奈再也忍耐不了了。孩童般无助地哭泣了起来……"
    l "呜呜呜呜，[player_name]，对了，呜……看看这些吧，我最近在做的东西，我的最后的心愿，我的『理想』……"
    "旁白把泷奈的电脑给了你。"
    "你颤抖着手，打开了屏幕，你看到的竟然是——"
    "和原版泷奈动画的前几集——主创倾注心血完成的质量优秀的那几集，风格类似的“同人续作”……"
    l "如果有的选的话，我真希望能一辈子产出这样美好的动画啊……如果我们的下一代孩子能沐浴在单纯美好的阳光下，受到名为真善美的水的浇灌……该多好……"
    l "可惜啊，能兼顾内容深度和传播广度，甚至还能经受得住这个时代变化莫测的突变摧残的作品，我这辈子可能确实做不到了……"
    show wrong
    $ renpy.pause(0.1, hard=True)
    hide wrong
    hide cry
    pl "泷奈！你还好吗……"
    show pangbai 1 onlayer above_screen
    p "啊，这个游戏的载体也快撑不住了……"
    p "我们就跳过所有的煽情和告别吧。泷奈讲完的时候，可能就真的要结束了。"
    hide pangbai 1 onlayer above_screen
    with Dissolve(0.5)
    l "我坚信，只要‘泷奈’的迷因还存在，还能维持着热度，一切就还有转机……"
    l "或许会有这样的一天呢？我能被回心转意的主创者寻回？"
    l "或许会有这样的一天呢？会有人类为我创作真的有价值的二创？"
    l "或许会有这样的一天呢？我能遇到自己的理想的朋友？"
    l "或许会有这样的一天呢？我能将善与美传播下去……"
    l "但如果没有人知道这些曲折复杂的真相，网上剩下的只有大泷奈的烂梗，我也终究竹篮打水一场空，无法达成我的理想……"
    show pangbai 1 onlayer above_screen
    p "所以啊，人类，这就是我们迷因生物的一点点自私愿望。"
    hide pangbai 1 onlayer above_screen
    l "所以我，才在弥留之际，靠着愚人节和泷奈的人气，靠着‘抽象游戏’的外衣欺骗你这位玩家进来玩，又擅自告诉你这样一个故事……"
    l "因为需要有玩家这样的真实人类知道真相，"
    l "因为只要有玩家这样的真实人类知道真相，"
    l "我这个迷因生物就还有存在下去的希望，"
    l "我……泷奈的，最真实的不为人知的本体意识，就还没有彻底死去……"
    show wrong
    play sound "wrong1.wav" volume 0.4
    $ renpy.pause(0.1, hard=True)
    hide wrong
    $ renpy.pause(0.1, hard=True)
    show wrong2
    $ renpy.pause(0.1, hard=True)
    hide wrong2
    show screen static_overlay
    pl "是不是……要说再见了……"
    l "谢谢陪我到这里的你……无论你是否相信，但我就是会偏执地觉得那灼人的理想是可以实现的……"
    pl "……"
    l "终究是受限于这个载体了，我没法真的跟你进行深度交流……"
    l "但我想擅自相信你，相信你会理解我的喜怒哀乐……"
    $ persistent.game_completed = True
    scene black
    show screen centered_text("相信你会相信我的理想——{w=0.1}\n那个真善美的世界，一定存在吧？")
    $ renpy.pause(3.5, hard=True)
    hide screen centered_text
    "……"
    hide screen static_overlay
    show wrong
    $ renpy.pause(0.1, hard=True)
    hide wrong
    $ renpy.pause(0.1, hard=True)
    show wrong2
    $ renpy.pause(0.1, hard=True)
    hide wrong2
    show screen static_overlay
    return