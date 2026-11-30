# For Your Interest

## About the R-Map

The R-Map is imported in sRGB, what this means is that if you want a roughness value of 0.5 your texture should have a value of `0.5^2.2 = 0.21763764082`.

Knight grabs that texture and applies the multiplier scalar parameter to it.\
After that they convert the result to a linear color space by powering it with \
1 / 2.2 = 0.4545....

Lets look at this logic applied for lets say roughness.

OutRoughness = (Rmap.g \* Roughness\_Multiplier) ^ (1 / 2.2);

***

## About other maps

The fresnel and aniso ramp are displayed ingame exactly as they are imported.
