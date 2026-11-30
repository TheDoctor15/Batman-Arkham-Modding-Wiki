# Cloth Fresnel (Fuzz)

Cloth fresnel is similar to the fresnel discussed in the page above. The main difference is that while that fresnel goes onto the basecolor, cloth fresnel will go into the specular and does not utilise a color ramp map.&#x20;

We are used to seeing our reflections at F0 on the material, cloth fresnel basically shows all reflections at F90 with the shape of a fresnel (instead of at F0).

Cloth fresnel is used to add fuzz shading to cloth materials. But can also be used for other use cases as it is just a fresnel in the specular.

To see if a material uses Cloth Fresnel you can look at the static parameters and check if Enable\_Cloth\_Fresnel is toggled on.

## Parameter setup

Above you read that theres a fresnel in the specular. The parameter that controls how strong this fresnel is at F90 is the Cloth\_Fresnel\_Multiplier scalar parameter. The reflectivity map in the Rmap is for the value at F0.

The cloth\_fresnel\_diffuse scalar parameter controls the falloff.

And then in the end the Reflectivity\_Multiplier multiplies with the whole reflectivity value from F0 to F90.

### Special case

`Poison_Ivy_BM3_Materials\Materials\Poison_Ivy_Shirt_MASTER_MAT` uses a 3-vector parameter called Cloth\_Fresnel\_Colour.\
The X coordinate of this vector is a multiplier for the F0 reflectivity. \
The YZW coordinates don't do anything.
