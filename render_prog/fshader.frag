#version 330
out vec4 f_color;
void main() {
    float d = length(gl_PointCoord - vec2(0.5));
    if(d > 0.5) discard;
    f_color = vec4(0.0,0.3,1.0,0.6);
}