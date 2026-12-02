# Eyes, Lens, Teeth

This page is about `Character_Shared_BM3\Materials\Batman_Eyeball_and_Teeth_Cinematic_Master_MAT`.

***

<figure><img src="../../../.gitbook/assets/Eye.png" alt="" width="563"><figcaption></figcaption></figure>

This material is quite special, this is because it is actually an Eye and Teeth material combined.\
WBM's DLC skins use an outdated standalone teeth master, but Rocksteady's skins use the mentioned shared one.

This is why in this page we will explain the eye part and teeth part separately.

### The UV's

{% hint style="info" %}
This sub section is only necessary to follow if you use the same material for both the Eyes and Teeth.
{% endhint %}

But first how does the game differenciate between the eye textures and teeth textures if they are both using the same mic?

The white square in the screenshot below is the UV box. We see that the eyes fall inside the UV box, but the teeth do not. The teeth UV's are moved by -1 on the X axis.&#x20;

<figure><img src="../../../.gitbook/assets/image (56).png" alt=""><figcaption><p>From pristine</p></figcaption></figure>

## The Eyes

### Texture parameter

* Eye\_Whites: The sclera of the eye diffuse
* Bloodshot\_Eye\_Whites: The sclera of the eye diffuse with bloodclots.
* Iris\_Emissive\_Map: Jokerfied iris emissive map.

### Scalar parameter

* eye\_Reflectivity: The amount of reflectivity the eye has.
* Eye Metalisity: The amount of metalisity the eye has.
* Eye Diffuse\_Multiplier: A multiplier with the diffuse map.
* Gauntlet\_Read: 0 is OFF, 1 is ON. Enables radio eyes.
* Glowing Eyes On Off: 0 is OFF, 1 is ON. Makes the eyes glow a single color.
* Bloodshot\_Eyes: 0 is OFF, 1 is ON. Swaps to the bloodshot eye textures.
* Jokerfied: 0 is OFF, 1 is ON. Makes the eye jokerfied (green).
* jokerfied\_multiplier: Amount of jokerfied effect.
* Eye\_SSS\_Colour\_Multiplier: A multiplier with the sss colour.
* Eye\_Roughness\_Multiplier: A multiplier to control the amount of roughness.
* Eye\_SSS\_Radius: Radius of the SSS
* Iris\_Refraction: Controls the iris refraction, just keep it 1.
* eye\_Reflectivity\_Multiplier: A multiplier to control the amount of reflectivity.

### Vector parameter

* Glow Colour: The single color the eye will glow when the **Glowing Eyes On Off** scalar is set to 1.
* Iris\_ColourOuter: The outer colour of the iris.
* Iris\_ColourInner: The inner colour of the iris.

***

## The Lens

The main reflectivity of the eye is given from the extruded translucent mesh (the lens) on top of the eyes. It uses fake emissive highlights driven by the **Glassy\_Reflection\_Intensity** parameter in order to give the eyeball a wet glossy.&#x20;

***

## The Teeth

The teeth are similarly shaded as the head material, where both use subsurface scattering for example.

### Texture parameter

* **Teeth Diffuse Map:** The main color of the teeth
* **Teeth Normal Map:** The teeth normal map
* **Teeth Roughness Reflection SSS Map:** The teeth R-map, set up the same way as the head R-map with a subsurface-scattering mask in the red channel. The other channels are as you're used to.
* **teeth\_SSS:** The subsurface (underlayer) color of the teeth.

### Scalar parameter

* Teeth Diffuse Multiplyer: A multiplier with the diffuse map.
* Teeth Reflectivity Multiplyer: A multiplier to control the amount of reflectivity.
* Teeth Roughness Multiplyer: A multiplier to control the amount of roughness.
* Teeth Transmission Multiplyer: A multiplier of the [transmission](../concepts/transmission.md) effect.
* Teeth SSS Multiplyer: Drives intensity of the SSS
* Teeth\_SSS\_Radius: Radius of the SSS

***
