#version 330

in vec2 in_pos;
uniform float point_size;
void main() {
    gl_Position = vec4((in_pos.x / 400.0) - 1.0, 1.0 - (in_pos.y / 300.0), 0.0, 1.0);
    gl_PointSize = point_size;
}
