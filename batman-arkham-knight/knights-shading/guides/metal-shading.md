---
cover: ../../../.gitbook/assets/image (64).png
coverY: 243.38028169014083
---

# Metal Shading

To create a pbr like metal you want your reflectivity and metalicity value both at `1.0`. Which is the maximum value.

### Something you might wanna know:

For metals the base color becomes the specular color. Or in technical terms: the R0 in the Schlick Fresnel term in the GGX gets replaced by the base color. Furthermore the base color itself is set to black.

### How to make metals look good in rain?

Rain lowers the reflectivity value by alot. So to make sure your metals keep looking good in the rain you want to up the reflectivity value by alot. \
"Wont this make my metals look bad?" No this is because reflectivity is clamped, the max value is `1.0`. \
A value as high as `4.0` is already enough.

Make sure you decrease the values of the non metal parts in the R-map. Or section the metallic parts in your mesh.
