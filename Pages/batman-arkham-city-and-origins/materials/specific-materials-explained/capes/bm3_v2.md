# BM3\_V2

Each state, and an additional set of twist normal maps, has their own UV maps in the mesh.\
UV0: Idle\
UV1: Glide\
UV2: Twist

{% hint style="info" %}
Read more about the cape mesh [here](../../../../batman-arkham-knight/meshes/character-meshes.md)
{% endhint %}

## Idle State

### Opacity Mask

The blue channel in the normal map acts as an opacity mask. Learn about opacity masks [here](https://dev.epicgames.com/documentation/en-us/unreal-engine/1.8---opacity-mask?application_version=4.27)

### R map and Transmission

Unlike materials you are used to, the red channel doesn't represent metalicity in this material. It is used as a transmission mask for the Glide state. Transmission refers to light passing trough the material. The green and blue channels are roughness and specularity as you're used to.

### Twists

When the Spine3 bone rotates a certain amount, the cape normals get replaced by the twist normal maps.\
This gets controlled by the Cape\_Twist RSkeletalMeshDrivenMaterialParameterConfig asset.\
Best to leave untouched.

#### Twist Normal Maps

There are two twist normal maps: `Batman_Cape_BM3_V2\Maps\Batman_BM3_V2_Cape_Twist_Left_N` `Batman_Cape_BM3_V2\Maps\Batman_BM3_V2_Cape_Twist_Right_N` One for a left twist and one for a right. These textures aren't parameters, so you have to edit the references in the textures tab in UPK explorer.

#### Twist Scalar Parameters:

**Twist\_Left**: Toggles the left twist \
**Twist\_Right**: Toggles the right twist

### Scalar Parameters:

**Micro\_Bump\_Tiling\_Multiplier**: Tiles the _Microbump_ texture.

### Texture Parameters:

**Colour\_Map**: The base color \
**Normal\_Map**: The normal map \
**Ref\_n\_Rough\_Map**: The shading map

***

## Glide State

### Opacity Mask

The red channel in the R map acts as an opacity mask. The green and blue channel in the R map is roughness and specularity as you're used to.

### Displacement

The material supports displacement. The cape gets displaced only during the Glide state. Learn everything about displacement here. \<link to displacement page>

### Scalar Parameters:

**Transmission\_Intensity**: how much light passes trough the object. **Glide\_Micro\_Bump\_Tiling\_Multiplier**: Tiles the _Microbump_ texture. **Cape\_Glide\_Toggle**: Toggles the glide state.

### Texture Parameters:

**Glide\_Colour\_Map**: The base color. **Glide\_Normal\_Map**: The normal map. **Glide\_Ripple\_Normal\_Map**: The normal map with ripple details. **Glide\_Ref\_n\_Rough\_Map**: The shading map.

***

## Common features

### Anisotropy

This material has as many others support for anisotropy. Anisotropy is documented [here](../../../../batman-arkham-knight/knights-shading/concepts/anisotropy/). You might notice that the **Anisotropic Ramp** texture parameter references `Batman_Cape_BM3_V2\Maps\Batman_BM3_Cape_Aniso_Ramp_Wind_D` This texture has a different blue and alpha channel then you're used to from a anisotropic ramp. These channels hold some extra maps for wind and ripple effects. The blue channel pans across the cape and acts as a mask for the wind/ripple effects. The alpha channel holds wind noise. You don't have to worry about these as the cape looks fine without these two.

### Microbumps

Read about Microbumps [here](../../../../batman-arkham-knight/knights-shading/concepts/microbumps.md). The only difference in this material is that is uses a different tiling parameter for the idle and glide state. The workings are the same.

### Fresnel

This material make use of a **Colour\_Ramp\_Map**. Read more about Fresnel [here](../../../../batman-arkham-knight/knights-shading/concepts/fresnel-colour-ramps/).
