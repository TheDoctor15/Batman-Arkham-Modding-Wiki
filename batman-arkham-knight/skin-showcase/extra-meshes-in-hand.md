---
description: Intermediate
icon: sword
cover: ../../.gitbook/assets/Screenshot 2025-05-02 223502.png
coverY: 162.5635687732342
layout:
  width: default
  cover:
    visible: true
    size: full
    mask: none
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Extra Meshes in Hand

To take your showcases to the next level you can add a mesh like a gun, bat or sword in the hand of the character. This guide will show you how!

{% hint style="info" %}
This method works for other bones then Gundummy too, so it's possible to add all types of meshes. For example: Hair, Jetpacks, Armor and more. For the sake of simplicity we will just document it with the Gundummy bones to add a gun in your character hand.
{% endhint %}

## Setting up the Mesh

Setting up the mesh is a relatively easy task.

Fitst, you need to import a base SkeletalMesh object in your package, for example the Red Hood gun mesh.

{% hint style="danger" %}
**Make sure to rename your mesh upon importing so it doesn't overwrite other assets.**
{% endhint %}

The package where you can find this mesh is:\
`Batman Arkham Knight\DLC\313101\Content\BmGame\CookedPCConsole\Playable_DLCRedHood_SF.upk`\
The Red Hood gun mesh is located inside the package above in this path:\
`DLC0_Redhood_Gun\Mesh\RH_GUN.SkeletalMesh`&#x20;

Look at the SkeletalMesh asset's bone tab and note the `Skeleton bone` name somewhere.

<figure><img src="../../.gitbook/assets/UPKE1.png" alt=""><figcaption></figcaption></figure>

Next up go to your own package and import the gun mesh, while importing change the bone name to one of the Gundummy bone names. \
For the **Right** hand its `Gundummy` \
For the **Left** hand its `Gundummy02` \
You can change the bone name while importing in the names tab, search for the name you noted above.

<figure><img src="../../.gitbook/assets/UPKE3.png" alt=""><figcaption></figcaption></figure>

{% hint style="info" %}
This isnt exclusive to only the Gundummy bone, or even the hands for that matter. For jetpacks you can use the bone name `Bip01_Spine3` for example.&#x20;
{% endhint %}

## Adding it to the character

With the mesh now imported and setup in your package its time to add it to your character.

Firstly, navigate to the `RCinematicBatman`, or alternatively `RCinematicCharacter` . \
And expand the object and select one of the `SkeletalMeshComponent`'s. (Preferably one without the SkeletalMesh property)

Add the `SkeletalMesh` property to the `SkeletalMeshComponent`&#x20;

<div><figure><img src="../../.gitbook/assets/UPKE4.png" alt=""><figcaption></figcaption></figure> <figure><img src="../../.gitbook/assets/UPKE5.png" alt=""><figcaption></figcaption></figure></div>

Finally reference your extra mesh, set up before in the guide, in the property.

{% hint style="info" %}
if doing this crashes your game add the property by exporting a different `SkeletalMeshComponent` from the same UPK and importing it over that component and preserving everything.

Need help? Ask in the discord servers
{% endhint %}

## Final Touches

Your mesh should now appear alongside the rest of the character.

But, there might be an issue where the extra mesh isn't on the right place. \
In this case the easiest solution will be to edit the FBX of the extra mesh itself.
