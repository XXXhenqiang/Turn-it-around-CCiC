#添加系统
init python:

    def reset_game_state():
        global collected_evidence, court_record, court_state
        collected_evidence = []
        court_record = CourtRecordData()
        court_state = CourtState()
    #添加证据系统
    class Evidence:
        def __init__(self,id,name,description,image):
            self.id = id
            self.name = name
            self.description = description
            self.image = image
 
    #添加证据函数
    def add_evidence(evidence_id):
        #检查【已收集列表】是否已有该证据
        for ev in collected_evidence:
            if ev.id == evidence_id:
                return  # 已存在，直接返回
        
        #从【所有证据列表】查找并添加
        for ev in evidence_list:
            if ev.id == evidence_id:
                collected_evidence.append(ev)
                return
    #添加法庭记录系统
    class CourtRecordData:
        def __init__(self):
            #存储已提交过的数据
            self.submitted_records = [] #元素是Evidence对象的引用
        def add_submitted_evidence(self,evidence):
            if evidence not in self.submitted_records:
                self.submitted_records.append(evidence)

    class CourtState:
        def __init__(self):
            self.testimony=[] #证言列表
            self.current_line = 0
            self.pressure_points = []
            self.player_pressure = 0 #辩护压力
            self.prosecutor_pressure = 0 #证人压力
            self.evidence_to_present = None #要出示的证据


default court_record = CourtRecordData()
default court_state = CourtState()
default evidence_list = []
default collected_evidence=[]

# 声明此游戏使用的角色
define k = Character("康宁(C)")
define w = Character("文贝拉(HP)")
define h = Character("小涵(Wet Lab)")
define s = Character("肖兽（Art）")
define f = Character("法官")
define b = Character("刘辩")
define j = Character("刘检")
define e = Character("? ? ?")
define c = Character("Cell")
define d = Character("Members(Dry Lab)")
define a = Character("众人")
#第一幕
label start:
    play music "audio/pink.ogg" fadein 1.0 loop

    # 显示一个背景。此处默认显示占位图，但您也可以在图片目录添加一个文件
    # （命名为 bg room.png 或 bg room.jpg）来显示。

    scene black
    #"Welcome to iGEM,[playername]"
    #show eileen happy 显示角色立绘。此处使用了占位图，但您也可以在图片目录添加命名为
    # eileen happy.png 的文件来将其替换掉。
    "{b}HainanU-China2025{/b}实验室..."
    e "怎么会......"with vpunch
    e "怎么会......我......"with vpunch
    e "什么都没干啊！"with vpunch
    e "为什么会这样...！！！！！！（跑）"with vpunch
    h "谁在那里！"
    h "...!!!怎么会这样！？完蛋了，全完了！！！"
    h "啊啊啊啊啊！！！！！！"with vpunch

    #第二幕
    scene bgg lounge 
    with fade
    "{color=#00ebc7}2025年X月XX日星期X，上午 地方法庭 第二休息室{/color}"
    b "{color=#3da9fc}(晚上吃什么......){/color}"
    show w normal
    w "......刘辩！"
    b "啊！文贝拉你来旁听吗"
    w "我来看看你状态如何，你真的相信队长有罪吗！？"
    b "我相信他是清白的，所以我要证明他无罪。"
    show w happy
    w "我看好你呦！都拜托你了"
    b "{color=#3da9fc}(有点紧张是怎么回事......){/color}"
    hide w
    show k smile
    k "呜呜呜...我怎么可能犯罪呢！你们要相信我啊！"
    hide k
    show w normal
    w "康宁队长！我...相信你，你为了团队的未来不会做那种事的。"
    k "!"
    hide w
    show k sad
    k "......我......"
    hide k sad
    show w happy 
    w "为了支持你我还特地穿了队服！"
    b "{color=#3da9fc}(这...真的合适吗？){/color}"
    b "队服？"
    w "是呀，我们团队人手一件哦！"
    # 此处添加证据模块（队服）
    $ evidence_list.append(Evidence("clothes","HainanU-China美丽的队服","没用的证物，但是有黑白两款哦","images/clothe.jpg"))
    $ add_evidence("clothes")
    #打开证据菜单
    show screen evidence_screen
    "恭喜您获得了[evidence_list[0].name],穿上队服一起找到真相！"
    b "总之，我一定会证明你无罪的"
    hide w
    show k sad
    k "......"
    hide k sad
    show w happy
    w "记得再看一遍{b}法庭记录{/b}哦，运筹帷幄才能决胜千里！"
    # 此处提示查看法庭记录模块（已提交证据）
    $ evidence_list.append(Evidence("dish","参与实验的培养皿","三个都被污染了，有一个检测出了可乐成分","images/dish.png"))
    $ add_evidence("dish")
    $ court_record.add_submitted_evidence(collected_evidence[1])
    show screen court_record_screen

    #第三幕
    scene black 
    "{color=#00ebc7}2025年X月XX日星期X 上午 地方法庭{/color}"
    scene bgg court
    hide w
    show f normal
    f "现在本院宣布，开始审理IGEM实验室未知异变一案。"
    hide f
    show j normal
    j "检方已准备完毕"
    hide j
    show b normal
    b "辩方已准备完毕"
    hide b
    show f normal
    f "检察官，请陈述指控。"
    hide f
    show j read
    j "被告——康宁，在事件当时，处于案发现场，检方已准备了他犯罪的证据，以及目击到他犯案的证人，检方将滴水不漏地证明被告有罪"
    hide j
    show f normal
    f "...原来如此，那么，审理开始。"
    hide f
    show j normal
    j "请第一位证人，小涵入庭。"
    hide j
    show h normal
    h "今天下午我到实验室帮忙，看到康宁慌慌张张处理实验设备，他一定就是在那时候动得手脚。"
    h "他让我晚上再过来，等我晚上赶到时，队长从实验室冲出来，我看到所有培养皿都被毁坏了。"
    h "真不敢相信队长居然做了这种事......"
    hide h
    show f normal
    f "嗯......辩方可以开始询问了。"
    #开始询问
    call start_court_debate_h from _call_start_court_debate_h

    #第四幕
    scene black
    "{color=#00ebc7}2025年X月XX日星期X 下午 地方法庭 第二休息室{/color}"
    scene bgg lounge 
    with fade
    show b normal
    b "被告，你再仔细回忆一下案发当天的经过，任何细节都要告诉我!"
    hide b
    show k sad
    k "......事到如今，还有什么好说的，我一定就是凶手了。"
    hide k
    show b normal
    b "！被告，连你自己都不相信自己，我要怎么帮助你呢！请你配合我的工作！"
    hide b
    show k normal
    k "......嗯，案发那晚我原本约了美工组的成员肖兽来参观"
    k "不过我们并没有遇见，他爽约了。"
    b "爽约了？"
    b "{color=#3da9fc}（好奇怪......）{/color}"
    $ evidence_list.append(Evidence("chat","康宁和肖兽约好去实验室的聊天记录","案发时间前，肖兽突然联系不上了","images/chat.png"))
    $ add_evidence("chat")
    #打开证据菜单
    show screen evidence_screen
    b "所以你为什么在实验室喝可乐？"
    k "......"
    show k mad
    k "肖兽说我审美有待提高...这简直不可理喻！"
    k "我心情郁闷在实验室灌起了可乐..."
    k "因为实验室不能饮食所以我被撞见才慌慌张张的......"
    b "{color=#3da9fc}(我的天哪，你真的是队长吗......){/color}"
    show k sad
    k "为什么无语！我看你在法庭上还挺能叭叭的......."
    hide k
    b "......啊？"
    b "{color=#3da9fc}(喂，我在法庭上是为了证明你清白啊，把你抓起来判十年就老实了...){/color}"
    b "咳，对了，关于剩余的两个培养皿为什么被污染，你有什么头绪吗？"
    b "{color=#3da9fc}(你最好有...不然我也没招了......){/color}"
    show k normal
    k "不知道，我做实验的时候生物安全柜看着没有异常。"
    hide k
    b "这样啊..."
    b "{color=#3da9fc}(感觉有必要调查一下这个什么生物安全柜......){/color}"
    b "{color=#3da9fc}(为什么我会这么感觉...?){/color}"
    b "我会尽我所能证明你的清白的，{b}trust me!{/b}"
    scene black
    b "{color=#3da9fc}(刚才那段，很帅吧...?){/color}"
    scene bgg lab
    with fade
    "{color=#00ebc7}{b}HainanU-China2025实验室...{/b}{/color}"
    b "！！！！！！这是！"
    b "{color=#3da9fc}(我有一个大胆的想法！这或许，就是真相!){/color}"
    $ evidence_list.append(Evidence("door","生物安全柜门把手","识别出了康宁的指纹","images/door.png"))
    $ add_evidence("door")
    $ evidence_list.append(Evidence("review","一鸣惊人的证物","案发当晚肖兽，康宁，小涵先后进出过实验室","images/review.png"))
    $ add_evidence("review")
    show screen evidence_screen

    #第五幕  
    scene black
    "{color=#00ebc7}2025年X月XX+1日星期X+1 地方法庭{/color}"
    scene bgg court
    with fade
    show f normal
    f "现在继续审理iGEM实验室未知变异一案。"
    hide f
    show j normal
    j "认输吧辩方，今天一定证明被告有罪！"
    hide j
    b "{color=#3da9fc}（一定要这么狠毒吗......）{/color}"
    show b no
    b "法官大人，根据我的调查，我认为，真正的凶手另有其人！"
    hide b
    show j wow
    j "!什么!"
    hide j
    show f wow
    f "！什么！辩方，我希望你在大胆猜测前进行了小心的论证。"
    hide f with dissolve
    show b normal
    b "为了证明我的推理，辩方要求传唤一名证人出庭"
    b"{color=#3da9fc}（只能硬着头皮上了！）{/color}"
    #开始询问
    call start_court_debate_c from _call_start_court_debate_c

    #尾声
    scene black
    "祝福你们，勇敢追梦的iGEMer们！！！"
    stop music fadeout 1.0
    #此处为游戏结尾
    return
    $ reset_game_state()


label start_court_debate_h:
    hide f
    show h normal
    h "今天下午我到实验室帮忙，看到冯队慌慌张张处理实验设备"
    menu:
        "等等！":
            with vpunch
            hide h
            show b think
            b "慌慌张张？可以具体描述一下吗？"
            hide b
            show h normal
            h "像是在擦拭什么东西，看到我之后他表现得很不自在"
            hide h
            b "{color=#3da9fc}（不自在？这是为什么......）{/color}"
            jump after_press_1

label after_press_1:
    show h wow
    h "他一定就是在那时候动的手脚！"
    menu:
        "等等！":
            with vpunch
            hide h
            show b think
            b "证人，你为什么这么确定是被告那时候动了手脚？"
            h "因为我亲眼看到他在处理那些可疑的东西！"
            $ evidence_list.append(Evidence("garbage","操作台旁的垃圾桶","找到了擦拭过可乐的纸巾和可乐瓶","images/garbage.png"))
            $ add_evidence("garbage")
            $ court_record.add_submitted_evidence(collected_evidence[2])
            menu:
                "异议！":
                    with vpunch
                    jump prosecutor_evidence_1

label prosecutor_evidence_1:
    hide b
    show j read
    j "我们在实验室的垃圾桶里找到了擦拭过可乐的纸巾和可乐瓶，被告那时是在处理可乐的痕迹，由此可知他是利用可乐污染了细胞培养皿，谋杀了实验用的细胞。"
    show screen court_record_screen
    hide j
    show b awk
    b "...呃......！"
    b "{color=#3da9fc}（......这简直就是证据确凿啊...）{/color}"
    b "{color=#3da9fc}（...总之，被告一定是清白的，我要找到证词里的漏洞！）{/color}"
    hide b
    show f think
    f "嗯......证据确凿，证人的证词也没有漏洞，我想......"
    menu:
        "异议！":
            with vpunch
            hide f
            j "!"
            h "!"
            show f wow
            f "！辩方，你还有什么好说的。"
            hide f
            show b no
            b "{color=#3da9fc}（一定...还有疑点！）{/color}"
            b " 法官大人，询问还没有结束，请让我进行询问！！！"with vpunch
            hide b
            show j happy
            b "哼哼哼，无谓的挣扎罢了"
            hide j
            show f normal
            f "好吧，可以继续询问，不过本院认为已经没有意义了"
            hide f
            "{color=#00ebc7}询问继续...{/color}"
            show h normal
            h "康宁让我晚上去补实验，等我晚上赶到时，他正跑出去。"
            hide h
            show b think
            b "冲出来？怎么冲出来？"
            hide b
            show j mad
            j "辩方，如果你再询问这种愚蠢且无意义的问题，就给我滚出法庭。"
            hide j
            b "{color=#3da9fc}（......要不要这样毒舌啊......）{/color}"
            show h sad
            h "我看到所有培养皿都被可乐毁坏了，真不敢相信队长居然做了这种事......"
            menu:
                "等等！":
                    with vpunch
                    hide h
                    show b think
                    b "证人，你确定你看到所有的培养皿都被可乐毁坏了！？"
                    hide b
                    show h normal
                    h "是的没错，我确定。"
                    jump objection_point_1

label  objection_point_1:
    menu:
        "异议！":
            with hpunch
            call screen evidence_selector_screen
            $ chosen_evidence_1 = _return
            if chosen_evidence_1 == "dish":
                hide h
                show b no
                b "法官大人，根据调查结果，只有一个培养皿检测出了可乐的成分，所以被告并不是蓄意为之，他是不小心影响了实验结果。"
                b "只是在实验室喝可乐而已，并没有“谋杀细胞”。"
                hide b 
                show j wow
                j "!"
                menu:
                    "异议！":
                        j "那也不能证明被告是无罪的，剩余两个培养皿不可能平白无故被污染！"
                        hide j
                        b "{color=#3da9fc}（......说的也是）{/color}"
                        jump final_1
                        
            else:
                hide h
                f "这与证词毫无关系！"
                $ court_state.player_pressure += 1
                if court_state.player_pressure >= 3:
                    jump final_2
                else:
                    
                    f "辩护人，请出示相关证据。"
                    jump objection_point_1  # 允许再次尝试

label final_1:
    show f wow
    f "现在宣布休庭,明日继续审理！"
    hide f
    "{color=#00ebc7}成功为康宁争取了更多时间...{/color}"
    return


label final_2:
    "{color=#00ebc7}审理似乎陷入了僵局"
    menu:
        "休庭":
            show f normal
            f "本院提议暂时休庭。"
            hide f
            return 

label start_court_debate_c:
    hide b
    show f wow
    f "......辩方！解释一下这是什么情况！"
    hide f
    show b normal
    b "这个细胞将说出案发当天的隐情"
    hide b 
    show j mad
    j "荒谬！辩方，我看你是梦到什么说什么！"
    hide j
    show c normal with dissolve
    c "咳咳......@$%%^^*&"
    hide c
    show f wow
    f "肃静肃静肃静！！！！！！"
    f "辩方！这是怎么回事！"
    hide f
    show b no
    b "法官大人，细胞怎么可能会说话呢？"
    hide b
    show j mad
    j "法官大人！我要求判辩方蔑视法庭罪！"
    hide j
    show f normal
    f "我同意检方的提议！"
    hide f
    b "{color=#3da9fc}（......我再也不敢了......）{/color}"
    show b no
    b "咳咳，总之经过我的调查，关键线索就是实验室的生物安全柜!"
    hide b
    show j happy
    j "哼哼哼，辩方，生物安全柜的把手上有被告的指纹，你是在帮我证明被告有罪吗！"
    hide j
    show f think
    f "辩方，我只给你一次机会，这个真正的凶手是谁？"
    menu:
        "康宁（C）":
            show f wow
            f "辩方，你快拉倒吧"
            hide f
            return
        "文贝拉（HP）":
            show f wow
            f "辩方，你到底在想什么？"
            hide f
            return
        "小涵（Wet Lab）":
            show f wow
            f "辩方，你是梦到什么说什么吗？"
            hide f
            return
        "肖兽（Art）":
            hide f
            show b no
            b "没错！真正的凶手就是美工组员！"
            b "生物安全柜的电源插头上检测出了指纹，而这指纹的主人就是肖兽。"
            $ evidence_list.append(Evidence("fingerprint","对插头处与把手处指纹的检测报告","证物更新，电源插头处仅检测出了肖兽的指纹","images/fingerprint.png"))
            $ add_evidence("fingerprint")
            $ court_record.add_submitted_evidence(collected_evidence[6])
            show screen court_record_screen
            hide b
            show j wow
            j "什么！"
            hide j
            show f wow
            f "！竟然有这事！检方传唤美工组员肖兽出庭！"
            jump after_press_2

label after_press_2:
    show f normal
    f "证人，请你陈述证词。"
    hide f
    show s normal
    s "案发当天？我和这案件根本无关，我只是一个美工组的成员。"
    hide s
    show b normal
    b "不，你与案件有关"
    $ court_record.add_submitted_evidence(collected_evidence[3])
    jump objection_point_2

label objection_point_2:
    call screen evidence_selector_screen
    $ chosen_evidence_2 = _return
    if chosen_evidence_2 == "chat":
        b "聊天记录显示你当天和被告约好了要去实验室参观"
        hide b
        show s awk
        s "！那...那又怎么样，我又没去实验室..."
        $ court_record.add_submitted_evidence(collected_evidence[5])
        menu:
            "异议！":
                with vpunch 
                jump objection_point_3
                        
    else:
        hide b
        f "这与证词毫无关系！"
        $ court_state.player_pressure += 1
        if court_state.player_pressure >= 5:
            jump final_4
        else:
                    
            f "辩护人，请出示相关证据。"
            jump objection_point_2  # 允许再次尝试

label objection_point_3:
    call screen evidence_selector_screen
    $ chosen_evidence_3 = _return
    if chosen_evidence_3 == "review":
        hide s
        show b no
        b "实验室出入记录显示你在被告进入实验室的前十分钟来过。请你解释！"
        hide b
        show s awk
        s "！我...我不知道......"
        menu:
            "异议！":
                with vpunch 
                jump objection_point_4
    else:
        hide s
        f "这与证词毫无关系！"
        $ court_state.player_pressure += 1
        if court_state.player_pressure >= 5:
            jump final_4
        else:
                    
            f "辩护人，请出示相关证据。"
            jump objection_point_3  # 允许再次尝试

label objection_point_4:
    call screen evidence_selector_screen
    $ chosen_evidence_4 = _return
    if chosen_evidence_4 == "fingerprint":
        hide s
        show b no
        b "证据证明，美工组员在案发当天进入过实验室，并且接触了存放培养皿的生物安全柜，导致培养皿里的细胞被污染"
        b "因此，美工组员才是真正的凶手！"
        hide b
        show f normal
        f "证人，你有什么想说的吗？"
        hide f
        show s awk
        s "......"
        show s sry
        s "......我确实来过实验室，而且被生物安全柜的电线绊倒了，回过神来我发现插座断触了。"
        s "我接好电源后害怕继续惹祸就立马离开了...... "
        s "我真的，不是故意的......"
        s "直到刚才我才发现，原来我才是真正的凶手......"
        hide s
        show j normal
        j "......"
        hide j
        b "果然是这样嘛......"
        show f normal
        f "那么，本院宣判，被告康宁————"
        hide f
        scene bgg free
        "......"
        jump end
        
    else:
        hide s
        f "这与证词毫无关系！"
        $ court_state.player_pressure += 1
        if court_state.player_pressure >= 5:
            jump final_4
        else:
                    
            f "辩护人，请出示相关证据。"
            jump objection_point_4  # 允许再次尝试

label final_4:
    scene black
    show f normal
    f "现在宣判，康宁将被逮捕"
    hide f
    "辩论失败"
    return


#第六幕
label end:
    scene black
    "{color=#00ebc7}2025年X月XX日星期X 校园 {/color}"
    scene bgg corridor
    d "我就知道队长是清白的！"
    show w happy
    w "好耶！好耶！"
    hide w
    show k fight
    k "虽然一路艰难，但是我们团队会越来越好的！"
    hide k
    scene bg team 
    with dissolve 
    a "大家一起朝着目标迈进吧！"
    "“加油！！！！！！”"with vpunch
    return
            
