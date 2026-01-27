import time
from space_network_lib import *

class BrokenConnectionError(CommsError):
    pass

class RelayPacket(Packet):
    def __init__(self, packet_to_relay, sender, proxy):
        super().__init__(packet_to_relay,sender,proxy)

    def __repr__(self):
         return f"RelayPacket(Relaying[{self.data}] to {self.receiver} from {self.sender})"

class Planet_Earth(SpaceEntity):
    def __init__(self, name, distance_from_earth):
        self.name = name
        self.distance_from_earth = distance_from_earth

    def __repr__(self):
        return f"SpaceEntity(name='{self.name}', distance_from_earth={self.distance_from_earth})"

    def receive_signal(self, packet: Packet):
        pass

class Satellite(SpaceEntity):
    pass

    def receive_signal(self, packet: Packet):
        inner_packet=packet.data
        if isinstance(packet,RelayPacket):
            print(f"Unwrapping and forwarding to {inner_packet.receiver}")
            transmission_attempt(inner_packet)
        else:
            print(f"Final destination reached: {packet.data}")
            print(f'[{self.name}] Received:{packet}')

network=SpaceNetwork(level=3)
Earth=Planet_Earth('Earth',0)
Sat1=Satellite('Sat1',100)
Sat2=Satellite('Sat2',200)
Sat3=Satellite('Sat3',300)
Sat4=Satellite('Sat4',400)

new_massage=Packet('its working', Sat1 , Sat2 )
p_final=Packet('hello from earth',Sat1,Sat2)
p_final2=Packet('Hello from Earth',Earth,Sat4)
p_Sat3_to_Sat4=RelayPacket(p_final2,Sat3,Sat4)
p_Sat2_to_Sat3=RelayPacket(p_Sat3_to_Sat4,Sat2,Sat3)
p_Sat1_to_Sat2=RelayPacket(p_Sat2_to_Sat3,Sat1,Sat2)
p_earth_to_sat1=RelayPacket(p_Sat1_to_Sat2,Earth,Sat1)



def transmission_attempt(packet):
    while True:
        try:
            network.send(packet)
            break
        except TemporalInterferenceError:
            print("waiting ,Interference...")
            time.sleep(2)
        except DataCorruptedError:
            print("Data corrupted, retrying...")
        except LinkTerminatedError:
            print('Link lost')
            raise BrokenConnectionError
        except OutOfRangeError:
            print('Target out of range')
            raise BrokenConnectionError
try:
    transmission_attempt(p_earth_to_sat1)
except BrokenConnectionError:
    print("failed Transmission")