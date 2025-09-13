#ifdef GL_ES
    precision mediump float;
#endif

varying vec3 v_worldPosition;
varying vec3 v_normal;
varying vec2 v_texCoords;

uniform sampler2D u_texture;
uniform vec3 u_lightPosition;
uniform vec3 u_lightColor;
uniform float u_ambientLight;

void main() {
    // Ambient
    vec3 ambient = u_ambientLight * vec3(1.0, 1.0, 1.0);

    // Diffuse
    vec3 lightDir = normalize(u_lightPosition - v_worldPosition);
    float diff = max(dot(v_normal, lightDir), 0.0);
    vec3 diffuse = diff * u_lightColor;

    vec3 result = (ambient + diffuse) * texture2D(u_texture, v_texCoords).rgb;
    gl_FragColor = vec4(result, 1.0);
}