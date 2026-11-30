---
icon: binary
---

# Boolean representation

{% hint style="info" %}
Its handy to know base2 representation but not necenecessary
{% endhint %}

_One bool to rule them all_

When looking at booleans in object properties we notice that instead of a true or false value there is an integer. Every integer represents 32 booleans in the object. On this page you'll learn how to handle booleans.

Firstly, we need to convert this integer from base10 to base2, in simpler terms: converting a decimal to binary. Here's a tool that we can use for that: \
[https://www.rapidtables.com/convert/number/decimal-to-binary.html](https://www.rapidtables.com/convert/number/decimal-to-binary.html)

Each bit in the number represents one boolean, starting from the bit with index 0, so the most left one,  to the bit with the highest index. 0 = False, 1 = True.

When one wants to access the 33th to 64th bool then one needs another boolean in the object properties. A third one for the 65th to 96th and etcetera.

#### Lets look at an example

Batmobile\_Body\_MASTER has one boolean object property called: bUsedWithSkeletalMesh.\
It has this value: 41943552\
In base2 that is: 00000010100000000000001000000000

We can see that the 10th, 24th, and 26th boolean are set to true.\
Going to upke in the descriptor tab we can now see what booleans they correspond to.

To do this we first need to figure out to what class this&#x20;

That gives us: bVertexOffsetBeforeSkinning, bDoPointCloudFalloffMin, and bSupportsMapViewPointCloud repectirespectively set to true.



