#version 330
in vec2 in_pos;
in vec2 in_vel;
uniform vec2 mouse;     // in screen pixels
uniform vec2 screen;    // current window size
uniform float radius;
out vec2 out_pos;
out vec2 out_vel;

float rand(vec2 co){
    return fract(sin(dot(co.xy ,vec2(12.9898,78.233))) * 43758.5453);
}

void main() {
    vec2 pos = in_pos;
    vec2 vel = in_vel;

    // Gravity
    vel.y += 0.5;

    // Mouse repulsion
    vec2 dir = pos - mouse;
    float dist = length(dir);
    if(dist < 30.0 && dist > 0.0){
        vel += normalize(dir) * 2.0;
    }

    // Wall collision
    if(pos.x < radius){
        pos.x = radius;
        vel.x = -vel.x * 0.5;
    }
    if(pos.x > screen.x - radius){
        pos.x = screen.x - radius;
        vel.x = -vel.x * 0.5;
    }

    // Floor collision
    if(pos.y > screen.y - radius){
        pos.y = screen.y - radius;
        vel.y = 0.0;
    }

    // Side drift
    pos.x += rand(pos) - 0.5;

    // Soft particle-particle collision (approx)
    vec2 separation = vec2(0.0);
    for(int i = 0; i < 4; i++){
        vec2 offset = vec2(rand(pos + float(i)), rand(pos + float(i+4))) * radius*4.0 - radius*2.0;
        float d = length(offset);
        if(d < radius && d > 0.0){
            separation += normalize(offset) * (radius - d) * 0.2;
        }
    }
    pos += separation;

    // Update
    pos += vel;

    out_pos = pos;
    out_vel = vel;
}
