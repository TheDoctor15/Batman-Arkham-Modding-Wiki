# WBGM

## Idle State

### Opacity Mask

The red channel in the **Alpha\_Map** acts as an opacity mask. Learn about opacity masks [here](https://dev.epicgames.com/documentation/en-us/unreal-engine/1.8---opacity-mask?application_version=4.27)

### R map

Unlike materials you are used to, the red channel isn't used. This is because the material doesnt utilize metalicity. The green and blue channels are roughness and specularity as you're used to.

### Twists

When the Spine3 bone rotates a certain amount, the cape normals get replaced by the twist normal maps.\
This gets controlled by the Cape\_Twist RSkeletalMeshDrivenMaterialParameterConfig asset.\
Best to leave untouched.

#### Twist Normal Maps

There are two twist normal maps, one for a left twist and one for a right.&#x20;

#### Twist Scalar Parameters:

**Twist\_Left**: Toggles the left twist \
**Twist\_Right**: Toggles the right twist

#### Twist Texture Parameters

**Cape\_Twist\_Left:** Normal map for the left twist\
**Cape\_Twist\_Right:** Normal map for the right twist

### Idle Scalar Parameters:

**Micro\_Bump\_Tiling\_Multiplier**: Tiles the _Microbump_ texture.

### Idle Texture Parameters:

**Colour\_Map**: The base color \
**Normal\_Map**: The normal map \
**Ref\_n\_Rough\_Map**: The shading map

***

## Glide State

### Opacity Mask

The green channel in the **Alpha\_Map** acts as an opacity mask. Learn about opacity masks [here](https://dev.epicgames.com/documentation/en-us/unreal-engine/1.8---opacity-mask?application_version=4.27)

### Transmission

Transmission refers to light passing trough the material. It is masked by the blue channel in the **Alpha\_Map**

### Displacement

The material supports displacement. The cape gets displaced only during the Glide state. Learn everything about displacement [here](../../../../batman-arkham-knight/meshes/concepts/displacement-morphs.md)

### Ripples

When Batman glides his cape shows ripples. The `batman_bm3_v2_glide\Batman_Bm3_V2_Cape_Wind_D` pans across the cape and acts as a mask for the wind/ripple effects. This texture isn'y editable as a parameter. Our recommendation is to not edit it either.\
If you want to edit it you should replace the reference in the mic's texture tab.&#x20;

### Glide Scalar Parameters:

**Transmission\_Intensity**: how much light passes trough the object. **Glide\_Micro\_Bump\_Tiling\_Multiplier**: Tiles the _Microbump_ texture. **Cape\_Glide\_Toggle**: Toggles the glide state.

### Glide Texture Parameters:

**Glide\_Colour\_Map**: The base color. \
**Glide\_Normal\_Map**: The normal map. \
**Glide\_Ripple\_Normal\_Map**: The normal map with ripple details. \
**Glide\_Ref\_n\_Rough\_Map**: The shading map.

***

## Common features

### Anisotropy

This material has as many others support for anisotropy. Anisotropy is documented [here](../../../../batman-arkham-knight/knights-shading/concepts/anisotropy/).

### Microbumps

Read about Microbumps [here](../../../../batman-arkham-knight/knights-shading/concepts/microbumps.md). The only difference in this material is that is uses a different tiling parameter for the idle and glide state. The workings are the same.

### Fresnel

This material make use of a **Colour\_Ramp\_Map**. Read more about Fresnel [here](../../../../batman-arkham-knight/knights-shading/concepts/fresnel-colour-ramps/)
