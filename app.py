import time
from space_network_lib import *
class BrokenConnectionError(CommsError):
    pass
class Satellite(SpaceEntity):
    pass

    def receive_signal(self, packet: Packet):
        print(f'[{self.name}] Received:{packet}')

network=SpaceNetwork(level=3)

Sat1=Satellite('Sat1',100)
Sat2=Satellite('Sat2',200)

new_massage=Packet('its working', Sat1 , Sat2 )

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
    transmission_attempt(new_massage)
except BrokenConnectionError:
    print("failed Transmission")