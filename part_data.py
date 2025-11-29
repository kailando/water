from modules import np
from consts import SCREEN_WIDTH, SCREEN_HEIGHT, NUM_PARTICLES

positions = np.random.rand(NUM_PARTICLES, 2).astype('f4')
positions[:,0] *= SCREEN_WIDTH
positions[:,1] *= SCREEN_HEIGHT
velocities = np.zeros_like(positions, dtype='f4')

particle_data = np.zeros(NUM_PARTICLES, dtype=[('pos','f4',2), ('vel','f4',2)])
particle_data['pos'] = positions
particle_data['vel'] = velocities

__all__ = ['particle_data']