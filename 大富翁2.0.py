# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
    
tel={(0,0):"宿舍",(1,0):"體育課",(2,0):"打掃",(3,0):"管理學",(4,0):"空地",(0,1):"宿舍烘衣機",(0,2):"校狗",
     (0,3):"停課",(1,1):"下雨天",(2,1):"藝術概論",(3,1):"空地",(4,1):"颱風天",(1,2):"矩陣",(2,2):"校狗",
     (3,2):"程式設計",(4,2):"蟲蟲突襲",(1,3):"微積分",(2,3):"英文課",(3,3):"大太陽",(4,3):"國文課",
     (-1,0):"宿舍打掃",(-2,0):"蟲蟲突襲",(-3,0):"校狗",(-4,0):"颳大風",(0,-1):"網路當機",(0,-2):"空地",
     (0,-3):"超商",(1,-1):"陰天",(2,-1):"空地",(3,-1):"數學導論",(4,-1):"宿舍停電",(1,-2):"四海遊龍",
     (2,-2):"超商",(3,-2):"失眠",(4,-2):"吹落葉機",(1,-3):"宿舍米蟲",(2,-3):"鏡心湖",(3,-3):"打掃",
     (4,-3):"書香亭",(-1,1):"東大茶飲",(-2,1):"打鼓練習",(-3,1):"偶遇朋友",(-4,1):"觀光客",(-1,2):"英文課",
     (-2,2):"天使麻辣",(-3,2):"圖書館",(-4,2):"空地",(-1,3):"巨森",(-2,3):"超商",(-3,3):"連假",
     (-4,3):"室友外送",(-1,-1):"宿舍打掃",(-2,-1):"助教課",(-3,-1):"疫情",(-4,-1):"校狗",(-1,-2):"看綜藝節目",
     (-2,-2):"打掃",(-3,-2):"空地",(-4,-2):"聽音樂",(-1,-3):"自助餐",(-2,-3):"上課遲到",(-3,-3):"導聚",
     (-4,-3):"室友外送",}

x=0
y=0
目前位置=(x,y)
血量=100


print("歡迎來到臺東大學 RPG")
print("目前位置:",tel[(x,y)])
print("血量:",血量)

while True:
    counter=input("請輸入 a)前進 b)觀看狀態 c)離開遊戲")
    import random
    ret = random.randint(1, 2)
    
    if counter==" a":
       z=input("請輸入 w)往北走 a)往西走 s)往南走 d)往東走")
       print("擲出",ret,"點")
       if z==" w":
          x=x
          y=y+ret
          if 血量<0:
                print("您已被榨乾(›´ω`‹ )")
                break
          else:
                if x==0 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("準備出發!!!")
                    血量=血量
                elif x==1 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("早八好累(✺ω✺)血量-10")
                    血量=血量-10
                elif x==2 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("擦黑板手很酸，血量-10")
                    血量=血量-10
                elif x==3 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("又要早起!教室很遠，血量-20")
                    血量=血量-20
                elif x==4 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                    血量=血量
                elif x==-1 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("清理冰箱有夠麻煩，血量-20")
                    血量=血量-20
                elif x==-2 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                    break
                elif x==-3 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("偶遇3號可愛狗狗，血量+40")
                    血量=血量+40
                elif x==-4 and y==0:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("風太大吹亂了頭髮，血量-10")
                    血量=血量-10
                elif x==0 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("用高溫烘衣服，導致被燙到，血量-10")
                    血量=血量-10
                elif x==0 and y==2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("偶遇13號狗狗，血量+40")
                    血量=血量+40
                elif x==0 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("老師有事停課一次，血量+50")
                    血量=血量+50
                elif x==0 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("網路當掉，沒有辦法看影片இдஇ，血量-20")
                    血量=血量-20
                elif x==0 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                    血量=血量
                elif x==0 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("飲料第二件打折(*ﾟ∀ﾟ*)，血量+20")
                    血量=血量+20
                elif x==1 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("鞋子濕掉了(┛`д´)┛!血量-20")
                    血量=血量-20
                elif x==2 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("作業很多又難，血量-40")
                    血量=血量-40
                elif x==3 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                    血量=血量
                elif x==4 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("颱風天放假(∗ ˊωˋ ∗)，血量+60")
                    血量=血量+60
                elif x==-1 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("飲料可以免費加珍珠(灬ºωº灬)，血量+40")
                    血量=血量+40
                elif x==-2 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("宿舍外一直有人打鼓，有被吵到，血量-30")
                    血量=血量-30
                elif x==-3 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("偶遇朋友，獲得投餵，血量+40")
                    血量=血量+40
                elif x==-4 and y==1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("觀光客很吵，覺得煩躁，血量-10")
                    血量=血量-10
                elif x==1 and y==2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("抄筆記+考試，血量-30")
                    血量=血量-30
                elif x==2 and y==2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("偶遇14號狗狗，血量+40")
                    血量=血量+40
                elif x==3 and y==2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("可以在宿舍做作業，血量+40")
                    血量=血量+40
                elif x==4 and y==2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                    break
                elif x==1 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("老師會和我們聊天，血量+20")
                    血量=血量+20
                elif x==2 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("上課很歡樂~血量+30")
                    血量=血量+30
                elif x==3 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("太陽過烈ㅍ_ㅍ快被烤乾，血量-20")
                    血量=血量-20
                elif x==4 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("早八很愛睏(=m=)血量-20")
                    血量=血量-20
                elif x==-1 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("鍋燒意麵便宜又好吃，血量+30")
                    血量=血量+30
                elif x==-2 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("去711取貨很開心~血量+40")
                    血量=血量+40
                elif x==-3 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("連假可以回家~血量+60")
                    血量=血量+60
                elif x==-4 and y==3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("室友幫忙代購，血量+50")
                    血量=血量+50
                elif x==1 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("涼爽的一天( ～'ω')～血量+40")
                    血量=血量+40
                elif x==2 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                    血量=血量
                elif x==3 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("一直抄筆記，很累!血量-20")
                    血量=血量-20
                elif x==4 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("要爬樓梯-_-很累，血量-30")
                    血量=血量-30
                elif x==-1 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("打掃樓梯很迅速，血量+10")
                    血量=血量+10
                elif x==-2 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("功課有解答!!血量+30")
                    血量=血量+30
                elif x==-3 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("害怕出門ヾ(;ﾟ;Д;ﾟ;)ﾉﾞ血量-50")
                    血量=血量-50
                elif x==-4 and y==-1:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("偶遇6號狗狗，血量+40")
                    血量=血量+40
                elif x==1 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("去買個晚餐等了好久，血量-10")
                    血量=血量-10
                elif x==2 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("微波食品微波到爆掉，血量-30")
                    血量=血量-30
                elif x==3 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("昨天晚上沒睡好，很累，血量-40")
                    血量=血量-40
                elif x==4 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("一大早的吹落葉有點吵，血量-30")
                    血量=血量-30
                elif x==-1 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("看綜藝節目很快樂ヽ(✿ﾟ▽ﾟ)ノ血量+50")
                    血量=血量+50
                elif x==-2 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("今天黑板很乾淨不用擦，血量+30")
                    血量=血量+30
                elif x==-3 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                    血量=血量
                elif x==-4 and y==-2:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("找到沒聽過的好歌~血量+40")
                    血量=血量+40
                elif x==1 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("當個米蟲整天待在宿舍不出門，血量+70")
                    血量=血量+70
                elif x==2 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("去靜心湖看到鴨子，血量+40")
                    血量=血量+40
                elif x==3 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("今天黑板很乾淨不用擦，血量+30")
                    血量=血量+30
                elif x==4 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("東西好吃又便宜，血量+40")
                    血量=血量+40
                elif x==-1 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("夾了很多菜算得很便宜，血量+40")
                    血量=血量+40
                elif x==-2 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("今天太晚起床導致遲到，血量-20")
                    血量=血量-20
                elif x==-3 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("老師請吃飯，省了一頓，血量+70")
                    血量=血量+70
                elif x==-4 and y==-3:
                    print("目前位置：",tel[(x,y)])
                    print("血量：",血量)
                    print("室友外送晚餐，血量+30")
                    血量=血量+30
                else:
                    print("你已無路可走，請選擇其他方向")
       elif z==" a":
         x=x-ret
         y=y
         if 血量<0:
            print("您已被榨乾(›´ω`‹ )")
            break
         else:
             if x==0 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("準備出發!!!")
                 血量=血量
             elif x==1 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("早八好累(✺ω✺)血量-10")
                 血量=血量-10
             elif x==2 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("擦黑板手很酸，血量-10")
                 血量=血量-10
             elif x==3 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("又要早起!教室很遠，血量-20")
                 血量=血量-20
             elif x==4 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==-1 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("清理冰箱有夠麻煩，血量-20")
                 血量=血量-20
             elif x==-2 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                 break
             elif x==-3 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇3號可愛狗狗，血量+40")
                 血量=血量+40
             elif x==-4 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("風太大吹亂了頭髮，血量-10")
                 血量=血量-10
             elif x==0 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("用高溫烘衣服，導致被燙到，血量-10")
                 血量=血量-10
             elif x==0 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇13號狗狗，血量+40")
                 血量=血量+40
             elif x==0 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("老師有事停課一次，血量+50")
                 血量=血量+50
             elif x==0 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("網路當掉，沒有辦法看影片இдஇ，血量-20")
                 血量=血量-20
             elif x==0 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==0 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("飲料第二件打折(*ﾟ∀ﾟ*)，血量+20")
                 血量=血量+20
             elif x==1 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("鞋子濕掉了(┛`д´)┛!血量-20")
                 血量=血量-20
             elif x==2 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("作業很多又難，血量-40")
                 血量=血量-40
             elif x==3 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==4 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("颱風天放假(∗ ˊωˋ ∗)，血量+60")
                 血量=血量+60
             elif x==-1 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("飲料可以免費加珍珠(灬ºωº灬)，血量+40")
                 血量=血量+40
             elif x==-2 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("宿舍外一直有人打鼓，有被吵到，血量-30")
                 血量=血量-30
             elif x==-3 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇朋友，獲得投餵，血量+40")
                 血量=血量+40
             elif x==-4 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("觀光客很吵，覺得煩躁，血量-10")
                 血量=血量-10
             elif x==1 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("抄筆記+考試，血量-30")
                 血量=血量-30
             elif x==2 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇14號狗狗，血量+40")
                 血量=血量+40
             elif x==3 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("可以在宿舍做作業，血量+40")
                 血量=血量+40
             elif x==4 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                 break
             elif x==1 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("老師會和我們聊天，血量+20")
                 血量=血量+20
             elif x==2 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("上課很歡樂~血量+30")
                 血量=血量+30
             elif x==3 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("太陽過烈ㅍ_ㅍ快被烤乾，血量-20")
                 血量=血量-20
             elif x==4 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("早八很愛睏(=m=)血量-20")
                 血量=血量-20
             elif x==-1 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("鍋燒意麵便宜又好吃，血量+30")
                 血量=血量+30
             elif x==-2 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("去711取貨很開心~血量+40")
                 血量=血量+40
             elif x==-3 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("連假可以回家~血量+60")
                 血量=血量+60
             elif x==-4 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("室友幫忙代購，血量+50")
                 血量=血量+50
             elif x==1 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("涼爽的一天( ～'ω')～血量+40")
                 血量=血量+40
             elif x==2 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==3 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("一直抄筆記，很累!血量-20")
                 血量=血量-20
             elif x==4 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("要爬樓梯-_-很累，血量-30")
                 血量=血量-30
             elif x==-1 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("打掃樓梯很迅速，血量+10")
                 血量=血量+10
             elif x==-2 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("功課有解答!!血量+30")
                 血量=血量+30
             elif x==-3 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("害怕出門ヾ(;ﾟ;Д;ﾟ;)ﾉﾞ血量-50")
                 血量=血量-50
             elif x==-4 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇6號狗狗，血量+40")
                 血量=血量+40
             elif x==1 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("去買個晚餐等了好久，血量-10")
                 血量=血量-10
             elif x==2 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("微波食品微波到爆掉，血量-30")
                 血量=血量-30
             elif x==3 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("昨天晚上沒睡好，很累，血量-40")
                 血量=血量-40
             elif x==4 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("一大早的吹落葉有點吵，血量-30")
                 血量=血量-30
             elif x==-1 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("看綜藝節目很快樂ヽ(✿ﾟ▽ﾟ)ノ血量+50")
                 血量=血量+50
             elif x==-2 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("今天黑板很乾淨不用擦，血量+30")
                 血量=血量+30
             elif x==-3 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==-4 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("找到沒聽過的好歌~血量+40")
                 血量=血量+40
             elif x==1 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("當個米蟲整天待在宿舍不出門，血量+70")
                 血量=血量+70
             elif x==2 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("去靜心湖看到鴨子，血量+40")
                 血量=血量+40
             elif x==3 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("今天黑板很乾淨不用擦，血量+30")
                 血量=血量+30
             elif x==4 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("東西好吃又便宜，血量+40")
                 血量=血量+40
             elif x==-1 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("夾了很多菜算得很便宜，血量+40")
                 血量=血量+40
             elif x==-2 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("今天太晚起床導致遲到，血量-20")
                 血量=血量-20
             elif x==-3 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("老師請吃飯，省了一頓，血量+70")
                 血量=血量+70
             elif x==-4 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("室友外送晚餐，血量+30")
                 血量=血量+30
             else:
                 print("你已無路可走，請選擇其他方向")
       elif z==" s":
         x=x
         y=y-ret
         if 血量<0:
               print("您已死透，遊戲結束!")
               break
         else:
             if x==0 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("準備出發!!!")
                 血量=血量
             elif x==1 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("早八好累(✺ω✺)血量-10")
                 血量=血量-10
             elif x==2 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("擦黑板手很酸，血量-10")
                 血量=血量-10
             elif x==3 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("又要早起!教室很遠，血量-20")
                 血量=血量-20
             elif x==4 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==-1 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("清理冰箱有夠麻煩，血量-20")
                 血量=血量-20
             elif x==-2 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                 break
             elif x==-3 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇3號可愛狗狗，血量+40")
                 血量=血量+40
             elif x==-4 and y==0:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("風太大吹亂了頭髮，血量-10")
                 血量=血量-10
             elif x==0 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("用高溫烘衣服，導致被燙到，血量-10")
                 血量=血量-10
             elif x==0 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇13號狗狗，血量+40")
                 血量=血量+40
             elif x==0 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("老師有事停課一次，血量+50")
                 血量=血量+50
             elif x==0 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("網路當掉，沒有辦法看影片இдஇ，血量-20")
                 血量=血量-20
             elif x==0 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==0 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("飲料第二件打折(*ﾟ∀ﾟ*)，血量+20")
                 血量=血量+20
             elif x==1 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("鞋子濕掉了(┛`д´)┛!血量-20")
                 血量=血量-20
             elif x==2 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("作業很多又難，血量-40")
                 血量=血量-40
             elif x==3 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==4 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("颱風天放假(∗ ˊωˋ ∗)，血量+60")
                 血量=血量+60
             elif x==-1 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("飲料可以免費加珍珠(灬ºωº灬)，血量+40")
                 血量=血量+40
             elif x==-2 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("宿舍外一直有人打鼓，有被吵到，血量-30")
                 血量=血量-30
             elif x==-3 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇朋友，獲得投餵，血量+40")
                 血量=血量+40
             elif x==-4 and y==1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("觀光客很吵，覺得煩躁，血量-10")
                 血量=血量-10
             elif x==1 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("抄筆記+考試，血量-30")
                 血量=血量-30
             elif x==2 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇14號狗狗，血量+40")
                 血量=血量+40
             elif x==3 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("可以在宿舍做作業，血量+40")
                 血量=血量+40
             elif x==4 and y==2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                 break
             elif x==1 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("老師會和我們聊天，血量+20")
                 血量=血量+20
             elif x==2 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("上課很歡樂~血量+30")
                 血量=血量+30
             elif x==3 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("太陽過烈ㅍ_ㅍ快被烤乾，血量-20")
                 血量=血量-20
             elif x==4 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("早八很愛睏(=m=)血量-20")
                 血量=血量-20
             elif x==-1 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("鍋燒意麵便宜又好吃，血量+30")
                 血量=血量+30
             elif x==-2 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("去711取貨很開心~血量+40")
                 血量=血量+40
             elif x==-3 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("連假可以回家~血量+60")
                 血量=血量+60
             elif x==-4 and y==3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("室友幫忙代購，血量+50")
                 血量=血量+50
             elif x==1 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("涼爽的一天( ～'ω')～血量+40")
                 血量=血量+40
             elif x==2 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==3 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("一直抄筆記，很累!血量-20")
                 血量=血量-20
             elif x==4 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("要爬樓梯-_-很累，血量-30")
                 血量=血量-30
             elif x==-1 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("打掃樓梯很迅速，血量+10")
                 血量=血量+10
             elif x==-2 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("功課有解答!!血量+30")
                 血量=血量+30
             elif x==-3 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("害怕出門ヾ(;ﾟ;Д;ﾟ;)ﾉﾞ血量-50")
                 血量=血量-50
             elif x==-4 and y==-1:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("偶遇6號狗狗，血量+40")
                 血量=血量+40
             elif x==1 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("去買個晚餐等了好久，血量-10")
                 血量=血量-10
             elif x==2 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("微波食品微波到爆掉，血量-30")
                 血量=血量-30
             elif x==3 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("昨天晚上沒睡好，很累，血量-40")
                 血量=血量-40
             elif x==4 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("一大早的吹落葉有點吵，血量-30")
                 血量=血量-30
             elif x==-1 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("看綜藝節目很快樂ヽ(✿ﾟ▽ﾟ)ノ血量+50")
                 血量=血量+50
             elif x==-2 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("今天黑板很乾淨不用擦，血量+30")
                 血量=血量+30
             elif x==-3 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                 血量=血量
             elif x==-4 and y==-2:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("找到沒聽過的好歌~血量+40")
                 血量=血量+40
             elif x==1 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("當個米蟲整天待在宿舍不出門，血量+70")
                 血量=血量+70
             elif x==2 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("去靜心湖看到鴨子，血量+40")
                 血量=血量+40
             elif x==3 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("今天黑板很乾淨不用擦，血量+30")
                 血量=血量+30
             elif x==4 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("東西好吃又便宜，血量+40")
                 血量=血量+40
             elif x==-1 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("夾了很多菜算得很便宜，血量+40")
                 血量=血量+40
             elif x==-2 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("今天太晚起床導致遲到，血量-20")
                 血量=血量-20
             elif x==-3 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("老師請吃飯，省了一頓，血量+70")
                 血量=血量+70
             elif x==-4 and y==-3:
                 print("目前位置：",tel[(x,y)])
                 print("血量：",血量)
                 print("室友外送晚餐，血量+30")
                 血量=血量+30
             else:
                 print("你已無路可走，請選擇其他方向")
    
       else:
          x=x+ret
          y=y
          if 血量<0:
                print("您已死透，遊戲結束!")
                break
          else:
              if x==0 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("準備出發!!!")
                  血量=血量
              elif x==1 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("早八好累(✺ω✺)血量-10")
                  血量=血量-10
              elif x==2 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("擦黑板手很酸，血量-10")
                  血量=血量-10
              elif x==3 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("又要早起!教室很遠，血量-20")
                  血量=血量-20
              elif x==4 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                  血量=血量
              elif x==-1 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("清理冰箱有夠麻煩，血量-20")
                  血量=血量-20
              elif x==-2 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                  break
              elif x==-3 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("偶遇3號可愛狗狗，血量+40")
                  血量=血量+40
              elif x==-4 and y==0:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("風太大吹亂了頭髮，血量-10")
                  血量=血量-10
              elif x==0 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("用高溫烘衣服，導致被燙到，血量-10")
                  血量=血量-10
              elif x==0 and y==2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("偶遇13號狗狗，血量+40")
                  血量=血量+40
              elif x==0 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("老師有事停課一次，血量+50")
                  血量=血量+50
              elif x==0 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("網路當掉，沒有辦法看影片இдஇ，血量-20")
                  血量=血量-20
              elif x==0 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                  血量=血量
              elif x==0 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("飲料第二件打折(*ﾟ∀ﾟ*)，血量+20")
                  血量=血量+20
              elif x==1 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("鞋子濕掉了(┛`д´)┛!血量-20")
                  血量=血量-20
              elif x==2 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("作業很多又難，血量-40")
                  血量=血量-40
              elif x==3 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                  血量=血量
              elif x==4 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("颱風天放假(∗ ˊωˋ ∗)，血量+60")
                  血量=血量+60
              elif x==-1 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("飲料可以免費加珍珠(灬ºωº灬)，血量+40")
                  血量=血量+40
              elif x==-2 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("宿舍外一直有人打鼓，有被吵到，血量-30")
                  血量=血量-30
              elif x==-3 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("偶遇朋友，獲得投餵，血量+40")
                  血量=血量+40
              elif x==-4 and y==1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("觀光客很吵，覺得煩躁，血量-10")
                  血量=血量-10
              elif x==1 and y==2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("抄筆記+考試，血量-30")
                  血量=血量-30
              elif x==2 and y==2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("偶遇14號狗狗，血量+40")
                  血量=血量+40
              elif x==3 and y==2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("可以在宿舍做作業，血量+40")
                  血量=血量+40
              elif x==4 and y==2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("蟲蟲突襲宿舍!!嚇死( º﹃º )")
                  break
              elif x==1 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("老師會和我們聊天，血量+20")
                  血量=血量+20
              elif x==2 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("上課很歡樂~血量+30")
                  血量=血量+30
              elif x==3 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("太陽過烈ㅍ_ㅍ快被烤乾，血量-20")
                  血量=血量-20
              elif x==4 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("早八很愛睏(=m=)血量-20")
                  血量=血量-20
              elif x==-1 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("鍋燒意麵便宜又好吃，血量+30")
                  血量=血量+30
              elif x==-2 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("去711取貨很開心~血量+40")
                  血量=血量+40
              elif x==-3 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("連假可以回家~血量+60")
                  血量=血量+60
              elif x==-4 and y==3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("室友幫忙代購，血量+50")
                  血量=血量+50
              elif x==1 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("涼爽的一天( ～'ω')～血量+40")
                  血量=血量+40
              elif x==2 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                  血量=血量
              elif x==3 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("一直抄筆記，很累!血量-20")
                  血量=血量-20
              elif x==4 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("要爬樓梯-_-很累，血量-30")
                  血量=血量-30
              elif x==-1 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("打掃樓梯很迅速，血量+10")
                  血量=血量+10
              elif x==-2 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("功課有解答!!血量+30")
                  血量=血量+30
              elif x==-3 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("害怕出門ヾ(;ﾟ;Д;ﾟ;)ﾉﾞ血量-50")
                  血量=血量-50
              elif x==-4 and y==-1:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("偶遇6號狗狗，血量+40")
                  血量=血量+40
              elif x==1 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("去買個晚餐等了好久，血量-10")
                  血量=血量-10
              elif x==2 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("微波食品微波到爆掉，血量-30")
                  血量=血量-30
              elif x==3 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("昨天晚上沒睡好，很累，血量-40")
                  血量=血量-40
              elif x==4 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("一大早的吹落葉有點吵，血量-30")
                  血量=血量-30
              elif x==-1 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("看綜藝節目很快樂ヽ(✿ﾟ▽ﾟ)ノ血量+50")
                  血量=血量+50
              elif x==-2 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("今天黑板很乾淨不用擦，血量+30")
                  血量=血量+30
              elif x==-3 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("蝦咪都沒有ʅ（´◔౪◔）ʃ")
                  血量=血量
              elif x==-4 and y==-2:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("找到沒聽過的好歌~血量+40")
                  血量=血量+40
              elif x==1 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("當個米蟲整天待在宿舍不出門，血量+70")
                  血量=血量+70
              elif x==2 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("去靜心湖看到鴨子，血量+40")
                  血量=血量+40
              elif x==3 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("今天黑板很乾淨不用擦，血量+30")
                  血量=血量+30
              elif x==4 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("東西好吃又便宜，血量+40")
                  血量=血量+40
              elif x==-1 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("夾了很多菜算得很便宜，血量+40")
                  血量=血量+40
              elif x==-2 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("今天太晚起床導致遲到，血量-20")
                  血量=血量-20
              elif x==-3 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("老師請吃飯，省了一頓，血量+70")
                  血量=血量+70
              elif x==-4 and y==-3:
                  print("目前位置：",tel[(x,y)])
                  print("血量：",血量)
                  print("室友外送晚餐，血量+30")
                  血量=血量+30
              else:
                  print("你已無路可走，請選擇其他方向")
    elif counter==" b":
        print("目前位置：",tel[(x,y)])
        print("血量：",血量)
    else:
        print("您已離開遊戲")
        break









                    










            
        
           
            
            
                
        
            









