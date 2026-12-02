# Fake Aniso

## What is Fake Aniso?

Fake Aniso is Rocksteady's solution to an anisotropic highlight. However this highlight isn't specular based. Its rather put on the base color, which is by all means NOT physicall accurate at all.

Most character materials have this feature and its quite customizable.

***

## How does it work?

### Coordinates

Knight makes use of screen space reflections for calculating the coordinates(UV) of the Anisotropic Ramp to achieve this effect. In the image below is the result shown, you can see that it follows the normals of the model.&#x20;

<figure><img src="../../../../.gitbook/assets/image (76).png" alt="" width="563"><figcaption></figcaption></figure>

Furthermore, the coordinates are shifted, scaled and rotated.\
These can be controlled with parameters, in this order:\
**fake aniso uv shift**: Shifts the anisotropy X-axis coordinates. (Ranged from 0 to 1)\
**fake aniso uv magnitude**: Scales the anisotropy coordinates. (The bigger the more zoomed out, you can actually see this as a sort of tiling)\
**fake aniso orientation**: Rotates the coordinates around the center, which is (0.5, 0.5). (0 is 0 degrees, 1 is 90 degrees)

***

### Regular Fake Aniso Workings

The Red and Green channels of the Anisotropic Ramp are separated, this is done because there are two layers of anisotropy. The red channel is the first layer, green the second layer.

The red channel is multiplied by the **Fake Aniso Brightness** value.\
The green channel is multiplied by the **Fake Aniso Brightness2** value, this then gets multiplied by the **Colour\_Map**.\
Both these layers are then added onto the base color.

***

### Colored Fake Aniso Workings

Poison Ivy's `Poison_Ivy_Shirt_MASTER_MAT` with its `Poison_Ivy_BM3_Cloth_Mat_INST` use colored fake aniso. This is how it works:

The **Anisotropic Ramp** map (RGB) is multiplied with the **Aniso\_Colour\_Map** (RGB).\
Then two layers are created, instead of seperating the channels like above this mat keeps the whole RGB for both layers. The rest works the same as above so:&#x20;

The _first layer_ is multiplied by the **Fake Aniso Brightness** value.\
The _second layer_ is multiplied by the **Fake Aniso Brightness2** value, this then gets multiplied by the **Colour\_Map**.\
Both these layers are then added onto the base color.

{% hint style="info" %}
The aniso coloring will be done by both the **Anisotropic Ramp, Aniso\_Colour\_Map** and **Colour\_Map** in _the second layer_**.** This is different from regular aniso where only the second aniso layer can add color taken by the **Colour\_Map**.
{% endhint %}

