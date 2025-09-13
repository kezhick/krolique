attribute vec3 a_position;
attribute vec3 a_normal;
attribute vec2 a_texCoord0;

uniform mat4 u_projViewTrans;
uniform mat4 u_worldTrans;

varying vec3 v_worldPosition;
varying vec3 v_normal;
varying vec2 v_texCoords;

void main() {
    v_worldPosition = (u_worldTrans * vec4(a_position, 1.0)).xyz;
    v_normal = normalize((u_worldTrans * vec4(a_normal, 0.0)).xyz);
    v_texCoords = a_texCoord0;
    gl_Position = u_projViewTrans * u_worldTrans * vec4(a_position, 1.0);
}