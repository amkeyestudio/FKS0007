from microbit import *

class AiCam:

    # AI模式
    FACE = 0
    COLOR = 1
    QR = 2
    CARD = 3


    def __init__(self):

        # =====================
        # 数据缓存
        # =====================

        self.faceXValue = 0
        self.faceYValue = 0
        self.faceValid = False

        self.colorValue = ""
        self.qrValue = ""
        self.cardValue = ""


    # =====================
    # 初始化串口
    # =====================

    def begin(self, tx, rx, baud):

        uart.init(
            baudrate=baud,
            tx=tx,
            rx=rx
        )

        sleep(200)



    # =====================
    # 读取数据
    # =====================

    def readData(self):

        if uart.any():

            line = uart.readline()

            if line:

                try:

                    line = line.decode("utf-8").strip()

                    self.parseLine(line)


                except:
                    pass



    # =====================
    # 数据解析
    # =====================

    def parseLine(self,line):

        if len(line)==0:
            return


        parts=line.split(":")


        if len(parts)<3:
            return


        mode=parts[1]


        # 防止二维码中出现冒号
        data=":".join(parts[2:])


        if mode=="FACE":

            xy=data.split(",")


            if len(xy)>=2:

                try:

                    self.faceXValue=int(xy[0])
                    self.faceYValue=int(xy[1])


                    if self.faceXValue!=0 and self.faceYValue!=0:
                        self.faceValid=True
                    else:
                        self.faceValid=False


                except:

                    self.faceValid=False



        elif mode=="COLOR":

            self.colorValue=data



        elif mode=="QR":

            self.qrValue=data



        elif mode=="CARD":

            self.cardValue=data



    # =====================
    # 设置模式
    # =====================

    def setMode(self,mode):

        if mode==self.FACE:

            cmd="MODE:FACE\r\n"


        elif mode==self.COLOR:

            cmd="MODE:COLOR\r\n"


        elif mode==self.QR:

            cmd="MODE:QR\r\n"


        elif mode==self.CARD:

            cmd="MODE:CARD\r\n"


        else:
            return



        # 和你的MakeCode一样发送3次

        for i in range(3):

            uart.write(cmd)

            sleep(50)



    # =====================
    # 人脸接口
    # =====================


    def faceDetected(self):

        return self.faceValid



    def faceX(self):

        return self.faceXValue



    def faceY(self):

        return self.faceYValue



    # =====================
    # 颜色接口
    # =====================


    def color(self):

        return self.colorValue



    # =====================
    # 二维码接口
    # =====================


    def qr(self):

        return self.qrValue



    # =====================
    # 卡片接口
    # =====================


    def card(self):

        return self.cardValue
