---
icon: music
---

# Audio

{% hint style="success" %}
## Thanks to AdbAshes for writing this guide
{% endhint %}

This is a guide for importing custom audio to Batman Arkham Knight but this should, in theory, work for Batman Arkham Origins and Batman Arkham City audio, you would just use the “AO and AC WAD Script.bms” script instead. For Batman Arkham Asylum, you would likely only have to use UPK Explorer. Please note that importing custom audio in this game is very difficult and involves using many tools. How these tools work is that you would need the original audio files that you would want to modify as this guide won’t sort all the audio files in the game though I will provide a resource to make it easier to find the audio files you’re searching for. So if you wanted to mod all of Nightwing’s audio or the Batmobile SFX then you will need to first find those audio files yourself and then you can mod them. Again I will provide a resource that will make it a bit easier to identify audio files but it isn’t 100% precise and will only make it easier for you to filter down Arkham Knight's many audio files to a smaller portion that you can sort through for your desired audio. This guide will go through modding voice lines as they cover editing both WAD files and UPK files. This would still be useful for music as that involves only WAD files and SFX which primarily involves UPK files. A limitation of music modding is that we can’t change the loops for music tracks. I still haven’t figured that out but if your music track is 2 minutes long and you replace it with a track that’s 3 minutes long, your custom track won’t finish and will restart after 2 minutes so be aware of that.

***

## Prerequisites: <a href="#h.7806tjs9w707" id="h.7806tjs9w707"></a>

<details>

<summary>ID-Daemon’s Batman Arkham Audio Extractor </summary>

This is the resource you will need to use to identify and extract Batman Arkham games’ audio files from the WAD files. It will identify the files extracted and will help you sort through the audio files for what you want [https://www.reddit.com/user/jbautista13/comments/gouolp/extract\_music\_arkham\_knightoriginscity/?rdt=59251](https://www.google.com/url?q=https://www.reddit.com/user/jbautista13/comments/gouolp/extract_music_arkham_knightoriginscity/?rdt%3D59251\&sa=D\&source=editors\&ust=1763758845967623\&usg=AOvVaw2aNXS4PnFdfSn5vm8bIssL)

</details>

<details>

<summary>Foobar2000 + Vgmstream component</summary>

Tool for listening to .wem audio files and converting to a common audio format such as .wav\
[https://www.foobar2000.org/](https://www.google.com/url?q=https://www.foobar2000.org/\&sa=D\&source=editors\&ust=1763758845968744\&usg=AOvVaw3djp__oDTvqjx2Y1GAyU1Y)

Vgmstream component is required for Foobar to be able to parse .wems. [This guide](https://wiki.hydrogenaud.io/index.php?title=Foobar2000:How_to_install_a_component) explains how to install components to Foobar.\
[https://www.foobar2000.org/components/view/foo\_input\_vgmstream](https://www.google.com/url?q=https://www.foobar2000.org/components/view/foo_input_vgmstream\&sa=D\&source=editors\&ust=1763758845969058\&usg=AOvVaw175j-c0awgsiPD0voZydkg)

</details>

<details>

<summary>Wwise</summary>

The tool used by the developers of the game which can convert our .wav/.mp3/.ogg/etc. to the required .wem format.\
[https://www.audiokinetic.com/en/products/wwise/](https://www.google.com/url?q=https://www.audiokinetic.com/en/products/wwise/\&sa=D\&source=editors\&ust=1763758845970433\&usg=AOvVaw2h3w8NCE2mBjx3Kdzg_oRU)

</details>

<details>

<summary>Luigi Auriemma’s QuickBMS</summary>

You will need to download “QuickBMS generic files extractor and reimporter” to use the QuickBMS scripts provided on my Nexus guide page. This is important for importing your custom sounds into the WAD files. The WAD files primarily contain voice lines, music, and some SFX, such as ambient sounds, so if you want to mod that then you will need QuickBMS.\
[https://aluigi.altervista.org/quickbms.htm](https://www.google.com/url?q=https://aluigi.altervista.org/quickbms.htm\&sa=D\&source=editors\&ust=1763758845972035\&usg=AOvVaw17rRGgeRb-HokuA5qqTYG9)

</details>

<details>

<summary>HxD Hex Editor</summary>

This will be needed to edit the audio stored in UPK files.\
[https://mh-nexus.de/en/hxd/](https://www.google.com/url?q=https://mh-nexus.de/en/hxd/\&sa=D\&source=editors\&ust=1763758845974758\&usg=AOvVaw194liDYJRkyNLLxoBg8XU-)

</details>

<details>

<summary>Microsoft’s Power Rename/PowerToys</summary>

Useful tool for batch renaming files. It will be useful for removing an ID tag after converting your custom WAVs to WEMs using Wwise.\
[https://learn.microsoft.com/en-us/windows/powertoys/](https://www.google.com/url?q=https://learn.microsoft.com/en-us/windows/powertoys/\&sa=D\&source=editors\&ust=1763758845973266\&usg=AOvVaw0ioSmN9BCL4_C3tFDYqg4Q)

</details>

<details>

<summary>AbdAshes’ Batman Arkham Audio Modding Guide</summary>

This will have some important tools I’ve made, found or modified for importing audio in these games.\
[https://www.nexusmods.com/batmanarkhamknight/mods/2230](https://www.google.com/url?q=https://www.nexusmods.com/batmanarkhamknight/mods/2230\&sa=D\&source=editors\&ust=1763758845975534\&usg=AOvVaw0bi5sucoiFIEsByFJN3V29)

</details>

***

## Steps: <a href="#h.vcncpghv7s0u" id="h.vcncpghv7s0u"></a>

### 1) Use ID-Daemon’s Batman Arkham Audio Extractor to extract the WAD files <a href="#h.cbnpisjtrtto" id="h.cbnpisjtrtto"></a>

I won’t explain the step-by-step in using his tool as the Reddit post already does a good job of explaining it but once you reach step 7 of the Reddit post you are going to use the wemscan.bms script I modified to extract all the banks into individual WEMs. This will categorize the WEMs with the corresponding name of the bank making it easier to sort through. To use the script first click on QuickBMS.exe (this can be found if you downloaded QuickBMS in the prerequisites)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXcBnt-I2JEj5yN_gV9VoeEKXZDuNah1i8piI9m7oVJ__CTsJK1RPNmChCprgveg_P1uB1cwSB7Xa88TsofJUuXlkMleLnTLHR8fuoE_BZAns95yIaTSojbXRAMRs6pW2WDw3N1gog=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

This will open up a file explorer window asking you to select your QuickBMS Script. Double-click on wemscan.bms.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXe91IUUQquM_7NwZ5KxVgE91SYnvJwthNd5Pw8Mz3M_ko14nXzUj15SuNJq3v1Urws81qrb1kNe5gFzfsJMvnpGPFkIwkuYA632x7ifcAmBAg7VfUcamCS4FlvVHp55LcOzYAOq=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

It will then go to another option asking you to select the files you want to extract. Select all the files extracted by ID-Daemon’s tool, excluding the WAD and the hashlist of course. Then press open on the bottom right of the window.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXci3JhAmOmSMy7Z22WEDbRHPzwRe7BgM2PPCsJ-rc3HUoh3vph_2x3Hmv2bLk9c-2CHS8OtqGt_50VFNYKaQlMyOMUi4cCnHBoNYCAaCnAOIztqUiu8ld5ml1_825nkxYx58tCv2w=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

It will now go to the final window asking you where you want to extract the files. Extract them anywhere you want though I’d recommend extracting it into its own WEM folder as it will be outputting 1000s of WEM files. Once you find a folder click on Save at the bottom right of the window to begin extracting.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdGb9a9RjrTegCDcFfkaDy-TUmN3mg22P1dFxICvZgO2z0m9ddjD8a1f0kA91uxMSvHySLKFZOhVctU6k6SypNW9tO8wbDfu-ipqmnl7frNcFML5OHbRB2nuytBVFAZPTNoQe2V=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

Now you will see your folder filled with all the WEMs contained in the WAD file you extracted with their Event Names making it easier to sort for what you want to modify. You are going to do these steps for each of the WAD files and then you can use Foobar to play the WEMs and sort through what you want. For example, if you wanted to find all of Nightwing’s voice lines a good place to start is filtering for any WEM that mentions “\_NW\_”. This will sort through all WEMs that are related to Nightwing whether that’s his voice lines or voice lines of people referring to Nightwing. Then you can work your way up to “DLG\_SCENES” which will refer to cutscenes, then to “DLG\_MAIN” which are voice lines for the main City of Fear story, then finally “DLG\_SIDE” which refer to side mission voice lines. Since Nightwing primarily focuses on Penguin side missions you can probably filter this further to any lines that mention Penguin.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXfB9YERIqOEK8Yjwz4pv8Cv-DzfKR2R5U1JEIoaxMMhlr5RVWhH44zDW-Sw0nQsllUeJW1e6oHPlIshfZCXUOKFO6cJ0Xgxnsg2krTx9DlguEQq6rIzXaeoNSdZr5maTgjaJhQy2Q=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

***

### 2) Convert WEMs to WAVs <a href="#h.lm5e9f3wej4q" id="h.lm5e9f3wej4q"></a>

NOTE: IT’S VERY IMPORTANT THAT YOU DON’T CHANGE THE NAMES OF YOUR AUDIO FILES OR ELSE YOU’LL RUN INTO ISSUES WHEN REIMPORTING. Once you have all the WEMs you want to modify sorted you can bring them to Foobar to convert them into WAVs. To do that simply select the wems in Foobar, right-click, “Convert”, and “Default”. Then select a desired output folder and it will quickly extract. VERY IMPORTANT: make sure your WAVs are exported to Mono 32000 Hz AT THE MOST. The reason is we want the size of our audio files to be as small as possible as the game can only accept WEMs that are the exact size of the original WEM. One byte off and your audio won’t reimport. Don’t worry, I’ve modified wemscan.bms so that it can reimport the wems and pad the extra bytes for smaller audio files so that they will match the size of the original audio files. But it will only work if your modified audio files are smaller than the original audio files. You can use something like Audacity to convert your WAVs to Mono 32000 Hz or really any audio editing software.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdyDwfIcneB_WsfBQtUmBZFoGyBcByVNbheJQgT8iT6pbHccYqpDOcdRfq-Nts_E4kzJYY_Q6Yb5-7vV7oBg_PMCWxLxCI2lKLunMgnxf6OR72z5anP5PIrWJck5QJhLVNZh2ve=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdDDkTE-71o9Km2AawNPWKKPTTlye7MsRpzOht_onDOlt7shU2Kpqyicovp75xR4BSzrExbdqOz6OGGorEmbYBCWzKGjvr-EIZwblusBnGgbprjgFf-jkLSRaFheskdr4dXPAR86w=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

***

### 3) Modify your audio WAVs and convert them back to WEMs <a href="#h.oc542220kr79" id="h.oc542220kr79"></a>

Now modify your audio WAVs using whichever audio software you like and once done we will open up Wwise to convert our audio to WEMs. If you’ve never used Wwise before here’s a good short video tutorial on how to convert them to WEMs. The only difference you will make is you will choose Vorbis Quality Medium or Low. THIS IS IMPORTANT. We want the size of our WEMs to be as small as possible ideally even smaller than the original WEM size. If you can’t do this then your custom WEMs won’t be able to be reimported. Once done, your .cache folder will contain all your .wems

[https://www.youtube.com/watch?v=39Oeb4GvxEc](https://www.google.com/url?q=https://www.youtube.com/watch?v%3D39Oeb4GvxEc\&sa=D\&source=editors\&ust=1763758845984964\&usg=AOvVaw1y7oyBLvF-TIbop1gIgYhW)&#x20;

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXe4zu5JUgy98w4TIgn_JkkjC212NPDq9CcnhycgNGGB27MSSTPQfGlmyEGRG6uj0zoLK-6JMRc5mGEMJD_mBVOCOdGj0-K8OtisMu4YdQ-ACkhDLXl-0bdvm9RMhyUkUqXhw83JQQ=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

Now you’ll notice there was a suffix added to the end of the WEMs (\_3F75BDB9). We need to remove that to be able to import our audio files. To do that, highlight all the WEMs and right-click on them. If you installed PowerToys/Power Rename you’ll see an option called Power Rename. Click that and it will open up the application. You’ll put the suffix in the search for box and leave the other box blank then you’ll hit Apply. Your WEMs should now be renamed with the suffix removed

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXeRt8B_5hl7Lvlo1vmP6NdwsS8nj_pz7cl-YKDbg7659wcShSXERwTreYamNbaTPOpiuTB_lnBvqevDwROnumMhZLlCQFv8R_s7101F7duWUtsgWJwwtYoJewcLUZNTUn4osdqfig=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXfqyGzMFzRMhZtwCmIAO2sPVMIJuzTdS76Lmv7URY9kDHv2lEKPzt4K9lvE1uQCJXCHGV3kldmAku5WLDkDJCGl1HhhpFH11RoKjR5VouQ1pRPLLZmfB8cyblZkAxK7spn4BF1z5A=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdCue89t7VDdLqOXENBuR67qTgwpzIG50QmFfHEXEBKYSTE-kfaTQOxtch1Hg2kcUHRnGmQUT121-_DA9sr4JAGynZW5XKdYd7bW5-mZG4-XJxHoz61GaRuPxKQswAJ8xf5vTtHjQ=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

***

### 4) Convert your Audio WEMs back into banks and reimport them into the WADs <a href="#h.lnc0hj5fhdo7" id="h.lnc0hj5fhdo7"></a>

Now that you have your custom WEMs ready, you are going to import them into the WADs. We’ll start by using the wemscan.bms script which can reimport the custom WEMs back into the banks. Go back to your QuickBMS folder and double-click on reimport.bat

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXekIcFDIjGfN91FWWd5fPB7ccIa6KGDfH3f_NMKk4BKIda8GdYMhFtqR4kPRis4yjreDOIdkfvYZzCCOORyQvL5RoT-JGp16emFn1nSJ6NbGh5i0U1WFmE0h09CLLM2M-4B4s6b=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

This will open up File Explorer again and you’ll have to choose your script. Select wemscan.bms and then select your entire list of banks and click open on the bottom right, after that, it will ask you to select the output folder. Select the same folder that contains all your custom WEMs as your output folder and then select save.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXfYX2thsEUakS-wNoYzejIKnD-yZw9GlaMoHnPZvEQEaIjCRkh31qnXC36RdyMjm0uJ8SWhOTF1tFnpPX908FT8TVhvLRscSyFvxjoT1v5ksm2mwuFTE36twKAQIJYuA_Jj61z3=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXci3JhAmOmSMy7Z22WEDbRHPzwRe7BgM2PPCsJ-rc3HUoh3vph_2x3Hmv2bLk9c-2CHS8OtqGt_50VFNYKaQlMyOMUi4cCnHBoNYCAaCnAOIztqUiu8ld5ml1_825nkxYx58tCv2w=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXek0xZ13jSEWeHzD0C18T7jD6IwUYTzuJjhzi7R3o9yv6K2W-gN9MJwrtuQtSRnwjMnLLT7kp4DRbMkiR2uR6UzQkx7QWXipOoAdEruowoFp2Zcn9xRgBjPvk2wF-EZTzVLmvAu0A=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

Your Script reimport should now be running but if you see messages like the below that says:

“Error: file "example.wem"

&#x20;      the reimport option acts as a reinjector, therefore you cannot insert a

&#x20;      file if it's larger than the original for not overwriting the rest of

&#x20;      the archive which cannot be loaded correctly:”

Then that means your custom WEM file is larger than the original. You can press y and then ENTER to skip them but those files that are larger won’t be imported so be wary of that.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXceVw4d5Wfa3WRk62fSOjeYz2keXq9hADBBhZk-mbXjvEJxrOGPSrw4blRLj4kPnw2dp8HdFUbNY8pOm2Qtvz_2TfzbRe1VrvmOe1XLup9HPFEeVqIaEkmF0vE8e9DwStXcl7MQjw=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

Now that you’ve added your WEMs back into the banks you can now add them back to the WAD files they came from. To do that, first, you’re going to drag my Hash Convertor.bat file to the same location as your modified banks. And then you’re going to drag a copy of ID-Daemon’s hashlist.txt in the same folder as the modified banks. Once you do that, double-click on the bat file and it should convert all the modified banks to their hashed name.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdRvoTZAknP7Kh6MZDZGeRjMkUPW8dbVe633eO1trBCdkEDxAqjOS-VeXnF5A_m3xCRcylh5SGl6NJQ9Rz8EyBT1yQtGRuq0uBfXIxmBI2Ho4no8_uCPG28hD61lfsDkTjht9IfJA=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXeg2B5hMWtiQwCxw5eu8NF3uDi6XWKPI3oMHxKfq0oMzkX6EmSAgsTV05IEj_Qx45DzUf6LyFyBoTb6nBoIFexfL9u1NiWO4w2F95qseEguY2sp8PyRMRX2O6_E9zQQVcEJ2JlOoA=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

Now open reimport.bat again. This time you’ll use a different BMS script. I modified Ekey’s Arkham Origins script to work with Arkham Knight WADs so if you’re modding Arkham Knight click AK WAD Script.bms otherwise if you’re modding Arkham City or Arkham Origins click AO and AC WAD Script.bms. Now it’s pretty much the same process except for the archives you are going to select the WAD files and for your output folder, you're going to select the folder that contains your modified banks. Make sure to remove the hashlist.txt file and the hash convertor.bat file from the folder before doing this.

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXfkm5mmmZq69BGQ-1LXNJPBtH8jzapCsgwxNJAccVTAWhrwXvg9JoGAvQ2fE9QfUFoLYjBA6AC8hs0zCaKqVwz30N8jbDOzolHgeoNbFbGJVHIcsX1kJ_1lWbBP8hLCUOh5mfPjiw=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXcyXHdnLTg22mh8C9ZpB18r7gXGzkntR-QNTp0zTDph7kglM6-OQydtip5PhjAVHF-KBgtvSpagPoQGNXRwCArMbaX-aHzdlI3AnygxSg45oH66v6MxL2TdOqDe-A-wFgdu_MQTDQ=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

![](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdmjrslv1T9DGy6VVNBZTzD8gbygWQ2u37AEp_G8Lu35axrIq8LMaPF7BxPhH0249qJ8xY7huoTTVf1ki4Qs_qXdENDW2hboZZwQOs_OB24u4mB5S9aFlwGxF_Jyj4WrUTeHg64uQ=s800?key=9bMUFWx_5RrWI2SAL8HgiWVf)

Now your WAD has been modified with your custom audio. You just have one last section to complete this audio mod.

***

### 5) Modify the audio in your UPKs <a href="#h.a54fggum781c" id="h.a54fggum781c"></a>

Now for the final part and arguably the most inconvenient section. You have to mod some audio files in the UPKs to ensure your audio mod has no issues. For voice modding you just have to mod cutscene audio files that contain multiple people. If you don’t do this then your cutscene audio while in-game will be mute. If you’re doing voice mods but didn’t mod cutscene audio that involves multiple people then disregard this step. If you’re looking to mod SFX this is probably the most important part as most of the SFX that are not ambient sounds in these games are likely stored in the UPKs. To start, you need to open up UPK Explorer and Hex Editor. I found a video while learning audio in this game that is really helpful for modding UPKs. Use it as a reference on how to decompress UPKs and extract/reimport the akbanks which will store the audio files. Open up the UPK files and explore their akbanks for what you need (this is for Arkham Knight so I’m not sure if they’re called something else in Arkham City or Origins) and once you find the akbanks, you need to extract them using UPK Explorer. For voice modding, These akbanks store a short snippet of the audio files in the WADs and you will have to use Hex Editor to modify the bytes of the original audio in these akbanks with your custom audio otherwise your audio will have issues in the game. You can search in hex the first 16 bytes of the original cutscene audio wem to see if it’s in the akbank. The akbank will share the same name as the banks you exported using Daemon’s tool so you can use that as a reference for finding your akbank in the UPK files. NOTE: You have to be swapping exactly the same amount of bytes of the original audio in these akbanks with your new audio. You’re likely not going to use all the bytes of your custom audio but that doesn’t matter as long as you swap all the original audio bytes with your corresponding custom audio bytes. If it’s SFX you're looking for then the entire audio file is probably stored in these UPKs in which case you can probably use the wemscan.bms script to extract, modify and reimport your custom audio. Just make sure to follow the same idea of having your custom wem be smaller than the original wem.

{% embed url="https://www.youtube.com/watch?v=88CDqi3fG58" %}

***

### 6) Make your mod <a href="#h.t5exl31cwcqy" id="h.t5exl31cwcqy"></a>

Now that you have your modified WADs and your modified UPKs, you’re ready to make them into a mod. For voice modding I generally store all my modified files in: “Batman Arkham Knight\DLC\418930\Audio Mod\Mod Name\CookedPCConsole\English(US)”. This is because this is the last folder in the DLC and so by storing it here, the game will prioritize our audio WADs and UPKs over the original. For music, unfortunately, you’ll have to replace the SFX\_1.wad. And that’s it, you can start the game and if you followed all the steps you should have a functional audio mod!
