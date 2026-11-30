# Armor physics: Kneepads

In this guide you will learn how to make kneepads, we will be looking at the kneepads for the [Batman: Arkham Shadow](https://www.nexusmods.com/batmanarkhamknight/mods/2063) suit mod made by TheDoctor and [Kbachani](https://next.nexusmods.com/profile/kbachani).

<figure><img src="../../../.gitbook/assets/image (47).png" alt=""><figcaption></figcaption></figure>

Do note that this guide is not definitive, it can be different for the type of pad you want to make. This guide only provides an example.

{% hint style="info" %}
The same logic is applicable to other pads as well
{% endhint %}

***

## Understanding how the pad behaves

The best way to figure out how you want your pad to move is by looking at how one behaves in real life.\
If you don't have immidiate access to a batsuit then blender or any other tool will work fine too.

Lets look at our knee pad relative to our leg in the default circumstance.\
The legs are straight and the kneepad is pointing perpendicular from the leg. Because this is the default circumstance all bones have a 0 degree rotation and translation.

Now we are going to look at the kneepad in the curcumstance that the calf is rotated **90** degrees down. This happens when you sit down for example. The kneepad seems to be rotated 20 or so degrees up now. Lets up that to **22.5** (Which is 1/4th of 90 degrees)

Keep these angles in mind for now.

## Setting up the mesh

Setting up the mesh is very easy, one just needs to place a bone that points perpendicular from the legs at the center of rotation of the kneepad. In this guide the bone is a child of the calf bone. \
To be specific the Arkham Shadow suit mod repurposes the BM\_bone\_L\_shin\_01 bone and its parent.\
Then rig the non flexible parts of the pad to that bone.

## Setting up the skeleton constraint

The behaviour we want to achieve is best doable with the feed constraint, learn about it here.

Because the kneepad seems to rotate only along one axis we only need to setup one feed constraint for the rotations per pad.

To start off, create a new RSkelControl\_FeedConstraint and add it to the AnimTree. Set as bone the bone you made for the kneepad.

Now we can fill in the properties using the information that we gathered:\
When the calf rotates we want the kneepad to rotate. Therefore, the calf is the source and the kneepad the destination.\
So **SourceBoneName** will be set to: `Bip01_L_Calf`.

Because we are working with rotation we will be setting both **SourceType** and **DestinationType** to `ROT_Rotation`.

Both the pad and the calf rotate in the same axis so we can set both **SourceAxis** and **DestinationAxis** to the same value, for us that will be: `SIMPLEAXIS_Z`.

### Setting the ranges

Its time to set the ranges;\
We stated before that when the calf (Source) is perpeperpendicular (90 degrees) to the thigh we want the kneepad (Destination) to rotate 22.5 degrees up. And ofcourse have that value go up the more the leg is bent. Or go down the less it is bent.

#### Source

We will start with the **SourceRange**:\
Our value for **Min** will be `0.0`, because it is where our range starts and our default circumstance.\
Our value for Max can simply be set to `90.0` because we are basing our motion on when the calf is perpendicular to the thigh.

For this specific kneepad we do not need to clamp the range because we want the pad to rotate the full positive range so **ClampToMax** will not be necessary. The calf bone will never rotate towards the negative range (smaller then 0 degrees) so **ClampToMin** will also not really be needed. however if you want to be safe you can set the **ClampToMin** bool to 1 to ensure that no weird animation issues like ragdolling cause issues.&#x20;

#### Destination

Figuring out the **DestinationRange** goes the same way:\
In the default circumstances the pad will not be rotated so the value for **Min** will be `0.0`.\
Then for our **Max** value we can  easily use `22.5` because we defined 90 degrees in the SourceRange.

### A different method for setting the ranges

This might be concidered a more mathematical aproach but can be preferable.\
The method looks at the full range of motion of the pad. So instead of the previous SourceRange of 0 to 90 degrees we are looking at 0 to 360 degrees. Which we then place in a 0 to 1 degree range.&#x20;

This is handy because the SourceRange is already 0 to 1 degrees. So only the destination range has to be set. Which we can figure out like this:

In the default circumstances the pad will not be rotated so the value for **Min** will be `0.0`.\
Then for a 22.5 degree angle at 90 degrees we can set our **Max** value to `0.25`.\
( 22.5 / 90 = 0.25 )\
Important to not do 22.5 /360 because we figured out our angle at 90 degrees not 360.\
Then ClampToMin can be set to 1 for the same reasons as stated earlier.

Exactly this is seen in the feed constraints of the kneepads for the Batman Arkham Shadow suit mod. Some skins made by the developers also make use of this method, take Nightwing for example.

This is the feed constraint for the left kneepad in the Batman Arkham Shadow suit mod made by TheDoctor and Kbachani:

<figure><img src="../../../.gitbook/assets/image (59).png" alt=""><figcaption></figcaption></figure>

***

## The result

Now everything is done it should look like this: (Disabled vs enabled)

<div><figure><img src="../../../.gitbook/assets/Screenshot 2025-11-11 004743 (1).png" alt=""><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/Screenshot 2025-11-11 004800 (1).png" alt=""><figcaption></figcaption></figure></div>



### Whats next?

What TheDoctor and Kbachani did is add a little translation to the pads so when the knee is bended the pad sticks out a bit more. \
This is achieved using the same logic above but then for rotation to translation instead of rotation to rotation. Maybe a nice exercise for you to figure out yourself.&#x20;

More translation on higher rotational values:

<div><figure><img src="../../../.gitbook/assets/Screenshot 2025-11-11 004839 (1).png" alt=""><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/Screenshot 2025-11-11 005447.png" alt=""><figcaption></figcaption></figure></div>

