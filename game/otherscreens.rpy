label name:
    scene livingroom
    show pangbai 3 onlayer above_screen
    $ player_name = "玩家"
    $ player_name = renpy.input("你的名字是———", default=player_name, length=20).strip() or player_name
    if player_name == "奶龙":
        "别这样，水仙会引发量子纠缠、时空悖论的。"
        "而且我们不想收到绿尸寒ww。"
        "所以我要把你踢回开头！！！"
        return
    elif player_name == "泷奈":
        p "别这样，水仙会引发量子纠缠、时空悖论的。"
        jump name
    elif player_name == "旁白":
        p "这……别的不说，我还在这儿呢。"
        jump name
    elif player_name == "爆爆龙":
        p "不知好歹！你要让泷奈大人的白月光杀出冥界吗？！"
        jump name
    elif player_name == "无敌暴龙战士":
        p "不知好歹！你要让泷奈大人的白月光杀出冥界吗？！"
        jump name
    elif player_name == "小七":
        p "这是总裁前夫！而且根据你七我三定论，你是小七我应该是小……"
        jump name
    elif player_name == "Dave":
        "不知道为什么，你能闻到一股咖啡香。"
        jump name
    elif player_name == "蓝耳":
        "画师来啦，没想到吧。"
        jump ch02
    elif player_name == "赦稷":
        "文案来啦，辛苦了喵。"
        jump ch02
    elif player_name == "氧化氟化铝" and "脏脏茶" and "氧化氟化铝脏脏茶":
        "程序" "我当然不会用这个名字！你又是谁！"
        "程序" "下不为例嗷！！！"
        jump ch02
    else:
        jump ch02
    
    return

label sex:
    menu:
        "我的性别是？"
        "男":
            p "嗯嗯，好的。"
            return
        "女":
            p "我持保留态度。"
            player "旁白宝子，你的身份证正反面打印中……"
            return
        "武装直升机":
            p "那你得小心点，我的性别是四联88mm防空炮。"
            return
        "沃尔玛购物袋":
            show pangbai 2 onlayer above_screen
            p "沃尔玛购物袋一点都不小众了！我不当了！"
            return
        "左转的红灯":
            show pangbai 2 onlayer above_screen
            p "左转的红灯最难等了啊啊啊啊啊啊啊啊啊啊啊———"
            hide pangbai 2 onlayer above_screen
            player "谁秒开的千鸟？"
            return
        "保密":
            p "好的———。"
            return

label xqx:
    hide pangbai 3 onlayer above_screen
    menu:
        "我的x取向是？"
        "yxl":
            show pangbai 1 onlayer above_screen
            p "没事我们这边不歧视yxl的。"
            return
        "囗囗囗":
            show pangbai 4 onlayer above_screen
            p "好吧对不起这个锁国区……"
            return
        "不愿透露":
            show pangbai 2 onlayer above_screen
            p "我的天呐，竟然是犹抱琵琶半遮面吗？我们泷奈会喜欢的！"
            return

label habbit:
    menu:
        "我的爱好是？"
        "赤石":
            return
        "x的绝对值（lxl）":
            return
        "谈恋爱":
            return
        "黄桃罐头":
            return

label whatdo:
    hide pangbai 2 onlayer above_screen
    menu:
        "{color=#FFFFE0}[player_name]{/color}" "（选个旁白不满意的）"
        "吃一口Ta":
            return
        "揍Ta一拳":
            return
        "谈论诗和远方":
            return


label ch11:
    show pangbai 1 onlayer above_screen
    p "泷奈，是我们黄海市的顶级千面男星，坐拥千万粉丝，所到之处无不带来亿万流量。"
    p "光是其原创剧集一经播出，其热度之高直接让貂哩貂哩、旧浪、静音、小蓝书等各大网络平台全面瘫痪。"
    p "老实说，他以前的人气只能算平平无奇。"
    p "他原本是同名动画片里圆滚滚的小萌物，奶声奶气的，特别可爱。"
    p "后来啊，喜欢可爱的泷奈的粉丝们开始搞二创，泷奈宝宝的表情包满天飞，逐渐让路人也用了起来，这小萌物直接就住进大家的手机里了。"
    p "可惜动画本身的热度不佳……"
    p "再后来AI火了，好家伙，有人让他在各种场合客串，还有唱歌，尤其是大家最喜欢的{w=0.2}‘我是泷奈我是泷奈我是泷奈……昨天阳光黯淡你恨我的肝空空……’。"
    p "我们最可爱的泷奈宝宝的人气就此一飞冲天……{w=0.2}但远比不上如今的规模。"
    p "到底是什么才让我们的泷奈从只会卖萌的小可爱，变成了如今最最顶流的千面男星呢？"
    #（背景切大奶龙）
    show nai3:
        align (0.5, 1.0)
        alpha 0.6
    with Dissolve(0.5)
    p "或许一切都得来自那个二创吧，小泷奈就此蜕变为了大泷奈。"
    p "那个二创就如同往反应堆里加入最后一块铀、{w=0.1}往老鼠屎里加入了一滴粥、{w=0.1}往男监狱加了跨性别男狱友一样，{w=0.2}点燃了一场爆炸，迎来了一场华丽的蜕变。"
    hide nai3
    show nai2:
        align (0.5, 1.0)
        alpha 0.6
    with Dissolve(0.5)
    p "无论是禁欲系男神，还是傲娇霸总，什么风格他都能驾驭。{w=0.3}无论任何题材任何故事，最后都会迎来他万变不离其宗的爽朗笑声，带给大家最真诚的快乐！"
    return

label ch12:
    hide pangbai 1 onlayer above_screen
    with Dissolve(0.5)
    player "泷奈，是我们黄海市的顶级千面男星，坐拥千万粉丝，所到之处无不带来亿万流量。"
    player "光是其原创剧集一经播出，其热度之高直接让貂哩貂哩、旧浪、静音、小蓝书等各大网络平台全面瘫痪。"
    player "老实说，他以前的人气只能算平平无奇。"
    player "他原本是同名动画片里圆滚滚的小萌物，奶声奶气的，特别可爱。"
    player "后来啊，喜欢可爱的泷奈的粉丝们开始搞二创，泷奈宝宝的表情包满天飞，逐渐让路人也用了起来，这小萌物直接就住进大家的手机里了。"
    player "可惜动画本身的热度不佳……"
    player "再后来AI火了，好家伙，有人让他在各种场合客串，还有唱歌，尤其是大家最喜欢的{w=0.2}‘我是泷奈我是泷奈我是泷奈……昨天阳光黯淡你恨我的肝空空……’。"
    player "我们最可爱的泷奈宝宝的人气就此一飞冲天……{w=0.2}但远比不上如今的规模。"
    player "到底是什么才让我们的泷奈从只会卖萌的小可爱，变成了如今最最顶流的千面男星呢？"
    #（背景切大奶龙）
    show nai3:
        align (0.5, 1.0)
        alpha 0.6
    with Dissolve(0.5)
    player "或许一切都得来自那个二创吧，小泷奈就此蜕变为了大泷奈。"
    player "那个二创就如同往反应堆里加入最后一块铀、{w=0.1}往老鼠屎里加入了一滴粥、{w=0.1}往男监狱加了跨性别男狱友一样，{w=0.2}点燃了一场爆炸，迎来了一场华丽的蜕变。"
    hide nai3
    with Dissolve(0.5)
    show nai2:
        align (0.5, 1.0)
        alpha 0.6
    with Dissolve(0.5)
    player "无论是禁欲系男神，还是傲娇霸总，什么风格他都能驾驭。{w=0.3}无论任何题材任何故事，最后都会迎来他万变不离其宗的爽朗笑声，带给大家最真诚的快乐！"
    return

label ch13:
    menu:
        "{color=#d2d2d24d}(依旧滚木选择）{/color}"
        "不是哥们，长这么正常吗原来。":
            return
        "不是哥们，长这么正常吗原来。":
            return
        "不是哥们，长这么正常吗原来。":
            return

label ch14:
    l "迷因这个概念，是从基因延伸来的，有相同之处也有不同之处。"
    l "基因，是生物遗传的最小单位，在生物代际间传递。"
    l "迷因，则是文化传播的最小单位。一种想法、一段旋律、一类习俗、一张梗图……人类脑海里的任何东西都可以是迷因。{w=0.2}通过人类的模仿、学习、交流，在人群中扩散。"
    l "两者的核心逻辑是相通的。"
    l "{i}都会有复制与传播{/i}：一个表情包被大量转发，就像一段基因在种群中扩散。"
    l "{i}都有变异{/i}：基因在复制时会发生突变，迷因在传播中也会被改编、再创作。"
    l "{i}都有自然选择{/i}：有利于生存的基因会被保留，而容易被记住、能引发共鸣的迷因更容易传播。{w=0.2}那些过时或难以理解的梗，则会逐渐‘灭绝’。"
    l "从这个角度看，人类文化就像一个巨大的迷因池。所有储存了人类想法的事物，都是迷因的载体。{w=0.2}人类既是迷因的宿主，也是它们传播的媒介。"
    return

label ch15:
    player "迷因这个概念，是从基因延伸来的，有相同之处也有不同之处。"
    player "基因，是生物遗传的最小单位，在生物代际间传递。"
    player "迷因，则是文化传播的最小单位。一种想法、一段旋律、一类习俗、一张梗图……人类脑海里的任何东西都可以是迷因。{w=0.2}通过人类的模仿、学习、交流，在人群中扩散。"
    player "两者的核心逻辑是相通的。"
    player "{i}都会有复制与传播{/i}：一个表情包被大量转发，就像一段基因在种群中扩散。"
    player "{i}都有变异{/i}：基因在复制时会发生突变，迷因在传播中也会被改编、再创作。"
    player "{i}都有自然选择{/i}：有利于生存的基因会被保留，而容易被记住、能引发共鸣的迷因更容易传播。{w=0.2}那些过时或难以理解的梗，则会逐渐“灭绝”。"
    player "从这个角度看，人类文化就像一个巨大的迷因池。所有储存了人类想法的事物，都是迷因的载体。{w=0.2}人类既是迷因的宿主，也是它们传播的媒介。"
    return

label ch16:
    show longnai 1
    menu:
        "比如说……这个游戏是什么？" if not opt1_chosen:
            $ opt1_chosen = True
            $ selected_count += 1
            player "比如说……这个游戏是什么？"
            l "我们迷因生物是完全依附于人类的想法的，我们只存在于人类共同想象的虚构世界中。"
            l "所以我们是没法直接跟人类世界接触的。必须要有一个载体，还需要你们人类主动愿意接触这个载体，那么我们才可以借载体跟你接触。"
            show pangbai 2 onlayer above_screen :
                align ( (1.03 if renpy.variant("android") else -0.0), 1.5 )
            p "而你，我的勇士，你竟然有胆量点进了这个如此抽象的游戏！所以我们真的很敬佩你，真是赤石英雄！"
            hide pangbai 2 onlayer above_screen
            player "可以别叫那个外号吗？听着好羞耻……"
            show pangbai 1 onlayer above_screen
            p "既然你是我们好不容易等来的人类，那我们肯定要拿最好的礼节对待你啊———"
            play sound "angels.mp3"
            show pangbai 2 onlayer above_screen
            p "所以你就从『无条件宠溺泷奈宝宝支援团』擢升为『泷奈酱唯一私人贴身秘书』了！"
            p "享受我们的泷奈的24小时陪伴吧！{w=0.2}以及好感度满了就能攻略那些……你懂的，旮旯给木的特殊CG……"
            hide pangbai 2 onlayer above_screen
            player "……"
            stop sound
            show pangbai 4 onlayer above_screen
            p "错了，你别退游戏好吗？我求你了。"
            hide pangbai 4 onlayer above_screen
            jump ch16

        "那些大笑泷奈，和你这位本体泷奈的关系？" if not opt2_chosen:
            $ opt2_chosen = True
            $ selected_count += 1
            player "那些大笑泷奈，和你这位本体泷奈的关系？"
            l "嗯……你觉得基因有自主意识吗？"
            player "那肯定没有呀。"
            l "没错，基因看似有着优胜劣汰的本能，但那其实完全是受客观现实规律支配导致的结果。{w=0.2}基因本身是没有任何自我意识的。"
            l "我们迷因生物也一样。{w=0.1}我们一般没有传统意义上的你们人类的自我意识，我的所有形象都完全依赖于你们人类对我们的印象的总和，我们的存在完全受到人类想法所支配。"
            l "这世界上别的那些泷奈都只是迷因分身，它们完全因人类的意志而存在，比如用来发表情包，用来做视频……所以没有任何自我意识。"
            show pangbai 1 onlayer above_screen
            p "所以说，你要珍惜下我们仨迷因生物哦。我们仨都是很难得的存在。"
            p "泷奈酱就不必说了。而我，作为万千旁白之一——就是因为人类玩的旁白的梗，而诞生的迷因生物。"
            p "我是之前陪着奶龙拍动画片时候的旁白，一直陪着泷奈到了现在。"
            hide pangbai 1 onlayer above_screen
            jump ch17

label ch17:
    show longnai 1
    menu:
        "诶？我感觉你的自我意识也很强啊，哥们……" if not opt3_chosen:
            $ opt3_chosen = True
            $ selected_count += 1
            player "诶？我感觉你的自我意识也很强啊，哥们……"
            show pangbai 1 onlayer above_screen
            p "哈哈，这么敏锐？正常来讲，我应该不会有那么强的自主意识的，但这个不好解释，之后再说了。"
            hide pangbai 1 onlayer above_screen
            if not opt4_chosen:
                jump ch17
            elif selected_count == 4:
                jump ch18
            else:
                jump ch16
        "等等，刚刚为什么说是‘我们仨’……我又不是迷因生物？" if not opt4_chosen:
            $ opt4_chosen = True
            $ selected_count += 1
            player "等等，刚刚为什么说是‘我们仨’……我又不是迷因生物？"
            show pangbai 3 onlayer above_screen
            p "哈？原来你不知道吗？"
            p "这第四个位置不是一直有个慈祥的老太太在跟我们一起吃饭吗？"
            hide pangbai 3 onlayer above_screen
            if not opt3_chosen:
                jump ch17
            elif selected_count == 4:
                jump ch18
            else:
                jump ch16

        
        
        
        
label ch18:
    show longnai 1
    menu:
        "刚刚到底为啥剧情走向会那么抽象？":
            player "刚刚到底为啥剧情走向会那么抽象？"
            l "你也知道的……现在大家会玩很多抽象梗，我们迷因生物会受其影响。"
            player "好吧，如果具体到泷奈的话，已经全是抽象梗了，真的还有谁能找得到原版泷奈的二创吗？"
            l "对……所以这个跟你接触的载体无论如何都会受到影响。我已经尽力让出现的那些梗还算好玩，而非恶俗了。"
            l "嗯……后续发生啥了也请你……包容点……我不见得能一直保持现在这样正常的样子……"
            return

label ch21:
    play music "star.mp3"
    scene room
    ####记得放立绘！！！
    show longnai 13



    menu:
        "真心的选择"
        "告诉泷奈，我其实真的很喜欢大泷奈呀，泷奈变成那样我会更喜欢！":
            scene black
            with Dissolve(1.0)
            "就这样，[player_name]与大泷奈过上了抽象幸福婚后生活。"
            "“和抽象大泷奈？是不是搞错了什么？我的正常泷奈呢？”你可能这样想。（当然也不排除您好这一口）"
            "总之这个选项的故事就到这里了，说不定会有人写与抽象大泷奈一起生活的同人后续呢。"
            stop music fadeout 0.5
            scene black
            show screen zhangjei_text("Normal Ending{w=0.5}  抽象幸福婚后生活")
            $ renpy.pause(2.5, hard=True)
            hide screen zhangjei_text
            menu:
                "是否返回主菜单？"
                "返回主菜单":
                    return
                "返回选项":
                    jump ch21
        "我够累了，我想休息一下，秘书的职位还是交给别人吧。":
            l "这样吗……我也不能强求你……"
            l "这个时候脱身也许是足够聪明的选择……"
            show pangbai 3 onlayer above_screen
            p "真的不再考虑考虑吗？"
            hide pangbai 3 onlayer above_screen
            pl "这就是我真心的选择了。"
            l "没事的……我们有缘再见……"
            show pangbai 4 onlayer above_screen
            p "……"
            hide pangbai 4 onlayer above_screen
            scene black
            with Dissolve(1.0)
            stop music fadeout 1.5
            "就这样，[player_name]离开了泷奈。"
            "可是，在这之后[player_name]除了抽象大泷奈，就再也没见过泷奈了。"
            "……"
            menu:
                "是否返回主菜单？"
                "返回主菜单":
                    return
                "返回选项":
                    jump ch21
        "抱抱泷奈，告诉他，无论你到底是什么，真相到底是怎样，我都愿意陪着你面对。":
            jump ch22

label ch31:
    menu:
        "当年的原版泷奈动画，到底是怎么会停更的？":
            pl "当年的原版泷奈动画，到底是怎么会停更的？"
            menu:
                "你当年动画里的朋友，为什么现在都不联系了？尤其是无敌暴龙战士？":
                    pl "你当年动画里的朋友，为什么现在都不联系了？尤其是无敌暴龙战士？"
                    menu:
                        "那些逆天的可怕的二创，为何你会放任它们滋长？明明你会因此死去……":
                            pl "那些逆天的可怕的二创，为何你会放任它们滋长？明明你会因此死去……"
                            menu:
                                "这个最了解泷奈的，最关心泷奈的旁白到底是什么存在？到底为什么会希望我能来了解泷奈呢？":
                                    pl "这个最了解泷奈的，最关心泷奈的旁白到底是什么存在？到底为什么会希望我能来了解泷奈呢？"
                                    menu:
                                        "最后，泷奈的……理想到底是什么……":
                                            pl "最后，泷奈的……理想到底是什么……"
                                            return

label ch32:
    menu:
        "讲出人物难以言喻的想法。":
            l "讲出人物难以言喻的想法。"
            l "对，一方面旁白在帮忙补充玩家您的想法……"
            "但另一方面，他说的剩下的话，其实是……"
            menu:
                "泷奈……你的心声吗？！":
                    play music "Neverendingstory.mp3"
                    pl "泷奈……你的心声吗？！"
                    l "……"
                    show pangbai 4 onlayer above_screen
                    p "……"
                    hide pangbai 4 onlayer above_screen
                    l "很可悲吧，私人旁白这个说法还是太委婉了点，不如说是……"
                    l "我唯一的朋友，我的幻想伙伴……"
                    show pangbai 4 onlayer above_screen
                    p "……"
                    hide pangbai 4 onlayer above_screen
                    l "啊，我继承了我的主创的所有特点。"
                    l "现实中的主创为了活下去，终究只能选择了离开，而我还在继续忍受着煎熬。"
                    l "只靠着一个幻想中的朋友，逃避着孤独，撑到今天……"
                    l "好可惜啊……如果旁白说的话，不是因为我潜意识里希望他这么说，而是真的有这样一位朋友，该多好……"
                    show pangbai 4 onlayer above_screen
                    p "我从来不觉得我是虚假的，泷奈……我……"
                    hide pangbai 4 onlayer above_screen
                    l "没事的，旁白，我感谢你的陪伴。可我还是得直面现实……"
                    show pangbai 1 onlayer above_screen
                    p "这也是为什么我会……"
                    #hide pangbai 1 onlayer above_screen
                    l "即使是靠着一个抽象游戏的伪装……"
                    #show pangbai 1 onlayer above_screen
                    p "也要把玩家您……"
                    l "骗进来，求着你来了解我的故事……"
                    hide pangbai 1 onlayer above_screen
                    pl "……"
                    l "我其实是真的没有朋友。"
                    l "很丑陋吧，对不起。"
                    menu :
                        "……"
                        "我不觉得你丑陋！你没有做错什么，你已经很坚强了……":
                            pl "我不觉得你丑陋！你没有做错什么，你已经很坚强了……"
                            return
                        "……我不知道该说什么……":
                            pl "……我不知道该说什么……"
                            return

