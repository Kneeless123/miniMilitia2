from player import *
from server import *
from client import *
import os
class Game():

    def launch(self):
        p = Player(10, 20, 2, 0.5, 0.5)
        players = [[900,900], [1000,660], [2000,700], [3400, 500]]

        # host = socket.gethostbyname(socket.gethostname())
        # port = 5050
        # sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # sock.bind((host, port))
        # sock.listen(1)
        # print("ADDRESS: ", host, " , ", port)
        # newConnectionsThread = threading.Thread(target = newConnections, args = (sock,))
        # newConnectionsThread.start()

        # try:
        #     sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        #     sock.connect((input("Enter server IP: "),6000))
        # except:
        #     print("Connection failed. Cannot find server. Make sure host and port are the same.")
        #     sys.exit(0)

        # ip = input("Enter ip: ")
        # port = int(input("Enter port: "))
        # host = int(input("Enter 1 if you want to host a game, 0 to join: ")) == 1
        # buffer = 1024

        # sip = None
        # sport = None

        # if not host:
        #     sip = input("Enter server ip: ")
        #     sport = int(input("Enter server port: "))
        # serAdd = (sip, sport)
        # skt = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
        # skt.bind((ip, port))

        p.screen.fill((50,100,200))
        running = True

        threading.Thread(target=p.anim).start()
        while running:
            # if host:
            #     rcv = skt.recvfrom(buffer)
            #     string = rcv[0].decode()
            #     players = [[int(float(string.split()[0])), int(float(string.split()[1]))]]
            #     send = f"{p.x} {p.y}".encode()
            #     skt.sendto(send, rcv[1])
            # else:
            #     send = f"{p.x} {p.y}".encode()
            #     skt.sendto(send, serAdd)
            #     rcv = skt.recvfrom(buffer)
            #     string = rcv[0].decode()
            #     players = [[int(float(string.split()[0])), int(float(string.split()[1]))]]


            p.f += 1
            p.f = min(216000, p.f)
            GameObject.clock.tick(GameObject.FPS)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    running = False
            if pygame.mouse.get_pressed()[0] and p.f%5 == 0:
                x, y = pygame.mouse.get_pos()
                x = x - GameObject.SCREEN_WIDTH/2 + p.width/2
                y = GameObject.SCREEN_HEIGHT/2 - y - p.height/2
                hyp = math.sqrt(x**2 + y**2)
                if x<0:
                    p.right = False
                else:
                    p.right = True
                if hyp != 0 and p.ammo > 0:
                    p.bullets.append(Bullet(GameObject.SCREEN_WIDTH/2 , GameObject.SCREEN_HEIGHT/2, x/hyp, y/hyp))
                    p.ammo -= 1
                else:
                    p.reloading = True
            
            p.camera(players)
            for b in p.bullets:
                b.draw(p.screen)
            pygame.display.flip()
            # os.system("cls")
            # print(p.bullets)
            # host.sndmsg = f"{p.x} {p.y}"
            # host.send_msg()
            # print(host.getmsg)

        GameObject.end()

g = Game()
g.launch()