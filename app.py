from space_network_lib import *
class Satellite(SpaceEntity):
    pass

    def receive_signal(self, packet: Packet):
        print(f'[{self.name}] Received:{packet}')

network=SpaceNetwork(level=1)

Sat1=Satellite('Sat1',100)
Sat2=Satellite('Sat2',200)

new_massage=Packet('its working', Sat1 , Sat2 )
network.send(new_massage)