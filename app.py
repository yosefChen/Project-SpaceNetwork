from space_network_lib import *
class Satellite(SpaceEntity):
    pass

    def receive_signal(self, packet: Packet):
        print(f'{self.name} Received:{packet}')