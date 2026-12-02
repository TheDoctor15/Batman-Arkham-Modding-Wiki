# R - Map

The R-map holds maps used for PBR.

The R-map is rendered in linear color but imported in knight with the sRGB color space. So all values mentioned are in _linear color_.

The R-map uses 3 channels; RGB (Red-Green-Blue)

* Red; Metalicity map
* Green; Roughness map
* Blue; Reflectivity/Specularity map

***

## Color Spaces (Important)

The R-Map is imported in sRGB, what this means is that if you want a roughness value of 0.5 your texture should have a value of `0.5^2.2 = 0.21763764082`.

Knight grabs that texture and applies the multiplier scalar parameter to it.\
After that they convert the result to a linear color space by powering it with 0.4545....

Lets look at this logic applied for lets say roughness.

`OutRoughness = (Rmap.g * Roughness_Multiplier)^0.454545;`

***

***

## Basic explanation of the PBR maps

{% hint style="info" %}
These aren't the universally best approaches, however this is a beginner friendly approach that gives you nice results.\
\
We assume that your `Metalicity_Multiplier`, `Roughness_Multiplier` and `Reflectivity_Multiplier` are all set to `1.0`&#x20;
{% endhint %}

### Red; Metalicity

This map determines whether something behaves like metal or not.

This map does not decide how much light gets reflected. It just tells what acts as metal and what doesn't, and how much something acts like a metal.

The best approach for making this map is by making the area's that are metal fully metallic (value of 1.0), everything else not (value of 0.0). Just like a mask.

<div align="left"><figure><img src="../../../.gitbook/assets/image (39).png" alt="" width="347"><figcaption><p>Example metalicity map</p></figcaption></figure></div>

### Green; Roughness

This map determines the rougness of a given surface.

The lower the value the more smooth a surface becomes. This makes it so more light reflects back into your eye, which makes the reflection look clearer and less blurry.

The higher the value the less smooth the surface becomes, which in turn reduces the amount of reflection and or makes it blurry. The opposite as written above.

The best approach for making this map is to make parts that you want more metalic/reflective to be less rough then parts you want to be fabric for example.

<div align="left"><figure><img src="../../../.gitbook/assets/image (40).png" alt="" width="345"><figcaption><p>Example roughness map</p></figcaption></figure></div>

### Blue; Reflectivity

{% hint style="info" %}
Reflectivity is similar but not exactly the same as specularity.
{% endhint %}

To get a physically accurate result you could make the whole channel a constant `0.5`.\
However Arkham Knight relies heavily on it's reflectivity, this is why adding variations in your reflectivity map is recommended. For area's that should be metallic you could ideally increase the reflectivity to `1` to create PBR accurate metalicity for example.\
And for a fabric surface decrease it.

<div align="left"><figure><img src="../../../.gitbook/assets/image (41).png" alt="" width="344"><figcaption><p>Example reflectivity / specularity map</p></figcaption></figure></div>

***

## Learn about PBR

Ofcourse the tips above isn't everything PBR has to offer. That's why it's highly recommended to visit these information sources to get a good understanding of PBR.

### General PBR basics:

* [https://learnopengl.com/PBR/Theory](https://learnopengl.com/PBR/Theory)
* [https://marmoset.co/posts/basic-theory-of-physically-based-rendering/](https://marmoset.co/posts/basic-theory-of-physically-based-rendering/)

### Texturing for a PBR pipeline:

* [https://www.a23d.co/blog/different-maps-in-pbr-textures](https://www.a23d.co/blog/different-maps-in-pbr-textures)
* [https://www.artstation.com/blogs/luismesquita/jGXd/everything-about-pbr-textures-and-a-little-more-part-2](https://www.artstation.com/blogs/luismesquita/jGXd/everything-about-pbr-textures-and-a-little-more-part-2)

