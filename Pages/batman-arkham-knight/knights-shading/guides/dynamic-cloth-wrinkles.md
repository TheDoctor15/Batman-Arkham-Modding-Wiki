# Dynamic Cloth wrinkles

To take your cloth to the next level dynamic cloth wrinkles are something you definetly need.

Wrinkles appear when a certain bone rotates a specific amount. Take for example real life when you rotate your upper body when wearing a shirt, wrinkles appear.

This guide will help you make this.

{% hint style="info" %}
This guide assumes you already know how to find your way trough modding arkham, this is why we wont fill in everything for you at every step but rather explain how it works and how it can be used.
{% endhint %}

***

## Picking a material

This effect is often called body blends or normal blends in materials. To achieve this effect we will use a material that supports this feature. Nearly all face materials support this feature, altough it is preferable to use a non skin material.\
These are all the ones that are usable for this effect:

### Gordon\_BM3\_Body\_MAT\_INST

This MIC is easy to understand and as bonus is quite nice to shade cloth with.\
Located at:`BmGame\CookedPCConsole\Playable_Gordon_Std_SF.upk` `Gordon_BM3_Materials\Materials\Gordon_BM3_Body_MAT_INST`&#x20;

### Poison\_Ivy\_BM3\_Cloth\_Mat\_INST

This MIC is not really recommended because it uses alot of scalar parameters which might  make it confusing to work with.\
Located at:`BmGame\CookedPCConsole\Showcase_Characters_PoisonIvy.upk` `Poison_Ivy_BM3_Materials\Materials\Poison_Ivy_BM3_Cloth_Mat_INST`

### Catwoman\_Torso/Legs\_L/R\_MIC

This MIC is easy to understand and is usefull for basic materials.\
Located at:`BmGame\CookedPCConsole\Playable_Catwoman_Std_SF.upk` \
`Catwoman_BM3_SplitMaterials\Materials\` \
`Catwoman_Legs_L_MIC` OR `Catwoman_Legs_R_MIC` OR \
`Catwoman_Torso_L_MIC` OR `Catwoman_Torso_R_MIC`&#x20;

***

## Setting up the material

Depending on what material you picked, the scalar paramter names will be different. \
For example, Gordon uses **Shirt\_Twist\_Left** and **Shirt\_Twist\_Right**.

What they do all have incommon are the texture parameter names:\
For the normal maps its: Wrinkle map compress, Wrinkle map extend.

Then we also have the Wrinkle Mask which is explained [here](../specific-materials-explained/head.md#wrinkles). Altough for this you can easily just use a full white texture as mask.&#x20;

***

## RSkeletalMeshDrivenMaterialParameterConfig

The **RSkeletalMeshDrivenMaterialParameterConfig** asset can change scalar parameter values inside MIC's depending on bone translation or rotation.&#x20;

Inside the asset there are 2 arrays. One for translation, the other for rotation.\
For translation the array is called **BoneDistanceConfig**.\
For rotation the array is called **BoneRotationConfig**.

For the wrinkles we need **BoneRotationConfig.**

**Here are the important properties:**

<table><thead><tr><th width="195">Property</th><th width="81">Type</th><th>Explanation</th></tr></thead><tbody><tr><td>ScalarParameterName</td><td>Name</td><td>The name of the scalar parameter we want to influence</td></tr><tr><td>BoneName</td><td>Name</td><td>The name of the bone we are looking at</td></tr><tr><td>Axis</td><td>Enum</td><td>The rotational axis of the bone we are looking at</td></tr><tr><td>Angle_FullyOff</td><td>Float</td><td>The bonme angle where the scalar should have its "off" value</td></tr><tr><td>Angle_FullyOn</td><td>Float</td><td>The bone angle where the scalar should have its Value_FullyOn value</td></tr><tr><td>Value_FullyOn</td><td>Float</td><td>The value the scalar should have when the Angle_FullyOn has been reached</td></tr></tbody></table>

### Setting the values

Depending on the kind of wrinkles you want you can set the values in the **BoneRotationConfig**.

Eg if you want to add wrinkles around the waist you can set the BoneName to one of the spine bones, or for the neck you can use the neck bone. There are alot of possibilities.&#x20;

&#x20;

