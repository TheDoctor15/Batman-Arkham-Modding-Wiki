# Lighting Models

## RegularLighting - Regular Blinn-Phong

It's the regular way of processing lighting for UE3 titles, albeit arkham city has a slightly custom spin on it. They have 2 specular highlights rendering on the same material, this can be seen with different Spec1 and Spec2 scalars. The specular power controls the actual power of each specular highlight, while the intensity controls how bright it is.

***

## [**AnisotropicLighting**](https://docs.unrealengine.com/udk/Three/AnisotropicLighting.html)

Works the exact same way as the regular blinn phong highlights but they are anisotropic.

***

## [CustomLighting](https://docs.unrealengine.com/udk/Three/CustomLighting.html)

Mostly used for eye materials; Does not have any notable customizable properties.\
![](../../../.gitbook/assets/eye.png)
