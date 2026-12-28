## Seb Suarez-Solis

I’m a **product engineer and composer**. Whether I’m playing percussion or working with a coding agent, I want a clear cue for when to come in.

[Portfolio](https://cbassuarez.com/portfolio) · [Email me](mailto:contact@cbassuarez.com) · [Play Word Drift (30s)](https://cbassuarez.com/labs/word-drift/)

### [nus](https://github.com/cbassuarez/nus) · A workspace for coding agents

I built a terminal, browser and editor in Rust. When you tuck the terminal away, a [row of lights](https://cbassuarez.com/portfolio/nus) tells you what each session is doing, even in a monochrome theme.

**■** Running　 **◆** Needs input　 **●** Finished

If Claude Code asks to run `cargo test`, you can [answer from the sidebar](https://github.com/cbassuarez/nus/blob/3566ee53c6ea4059da47ebfa05848db785a90bbe/spikes/composite/src/agent.rs#L404-L446) without hunting through tabs.

### [dmosh](https://dmosh.com/about/#example) · A video editor for breaking footage on purpose

You can glitch just one moving subject in the browser. When I hid a flower in a test clip, SAM 2.1 latched onto the wrong petals. I added a check that [caught all 14 false selections](https://github.com/cbassuarez/dmosh/blob/9abff0da581ad9c85f981670a03fde43fc4960d6/docs/subject-tracking-evaluation.md#actual-clip-and-controlled-failures) in that test. The editor leaves those frames clean and flags them for review.

### [Retwin](https://retwin.app/?example=room#start) · From a 3D scan to tape on the floor

I built Retwin so installers can lay out a 3D model at full scale with tape. To find a circular panel in a partial scan, I trained an 80-parameter network. It picked the right surface in [428 of 500 simulated scenes](https://github.com/cbassuarez/retwin/blob/29ba66e17b02eeeed136984e3ae24d611f87b0bf/docs/model-card.md#reproduced-results) with heavy data loss, up from 233 with geometry alone.

### [ContinuoNet](https://github.com/cbassuarez/continuonet) · A model that improvises at the keyboard

I trained a recurrent network on recorded harpsichord performances. Two chords can each fit under one hand and still be impossible to connect. My [fingering solver](https://github.com/cbassuarez/continuonet/blob/318791b391dee5082589669aadf6634c6c126fd6/player/FINGERING.md) tracks which keys are still down and whether a free finger can reach the next note.

[<picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/cbassuarez/continuonet/318791b391dee5082589669aadf6634c6c126fd6/docs/passacaglia-still.png"><img width="100%" alt="Hear ContinuoNet improvise the upper voices over Bach’s repeating bass line." src="https://raw.githubusercontent.com/cbassuarez/continuonet/318791b391dee5082589669aadf6634c6c126fd6/docs/passacaglia.gif"></picture>][take]

[Play the four variations][take] · Bach wrote the bass line. ContinuoNet improvised the upper voices.

---

My portfolio also runs in a terminal. Try `ssh portfolio@ssh.cbassuarez.com` and press `q` to leave.

[take]: https://cbassuarez.com/labs/continuonet/#k=Cm&m=3%2F4&n=4&s=374461&b=C2*2+C3*1+%7C+G3%3An*2+Eb3*1+%7C+F3*2+G3%3An*1+%7C+Ab3*2+F3*1+%7C+G3%3An*2+D3%3A6*1+%7C+Eb3*2+B2%3A6*1+%7C+C3*2+F2*1+%7C+G2%3A4-n*3&f=C2*3&i=organ&q=65&g=passacaille&r=french&e=0.75&c=key&p=AQQ9AOQCxwH5AsQB-gLEAfgCyQH0AsUB6ALHAeoCxAGlBJYDuQH5AsUB7QLHAeICwwHpAsgB6AK5AeMCyAGoBJoDwAHhAsAB5gLIAfgCyQHuAsMB8gLJAYEDugGJBJMDwQH0AsIB8QK7AeECuQHwArMB4gK0Ad0CuwHaBJSSASQA1AI8AKIEPwBLQwCwAT9ZyQNIWYABMLIBxgFDDPgFN7sB5QI7AOgCPgDrAjP5AsIBOgizAT8OrgE1rgHjAkEAYDgH4QI8BN8CRFdXQVtbRF4qQS8wNzC4AT4AuwFHAMQBQ6QBFzgg4QJIAIgBPAXaAj8E9AFEswG5AUFCHT8eWDVcvQE8BroBRALBAUEBwAE3wAHeAkMAtQE7B0g-CNACO06CAkddT0NUZjJmuQE6AJ0EPhGrAUEGpQEzrgHSAj8AJzcF-wFBJCRDMVY_WrQBN1pJL1rFATcFnAQ7AL8BPgC5ATDCAegCPACyATMESTNW-wE_W1Y8Xq4EKVe6ATUCEDgAUjcSEjUTWzg7WTMnEjIUEjATEysUogQyAPUBNwLzATuRAoYCOAIbMgf4ATcWDjgQDTcQEDUTEDcTqAEkrQH-AjMA4QE_D7cEPBPgAjXLASI3KSM4JBg3GRw1IiAwIa4BNwCuATwAsAE3uQHjAj4GqQFDAckBOwVEO1KGAj5fowFEHxdDGBpBHBc_Ih5BIyEzJMQBQwC8AToDuQE1wgHqAkEAhAE4AqYBPAjOAkR_KDgtnAFBAFlEXFQ3W8YBSgCUAT4DsQFDA64BR48BMjgyzQJIAFg8BJgEPwbJAURSUkhVUz4oGz8hIEQPVEEUIkMmHDUfvQFBAB9ECK8BQxgQQRwNQxcVQRotPzEiNyXUAj4A2QJDAFo7AdcCR1tWQ1lLR1FgMmPCAToP3wJDABtGALABQR4NQxAMQQ8QPxIRPhNSM1fSAkMAJj8H3QFEJh9GLVM6WrQBQwDlAkE8Ej8WFz4bHDwjIC8krgE7ALEBPgCxATC5AdsCPwAoPAa5BjceqwJBCCRDLSc_KilDLys_MCc-KCU_Ki8pL8cBNQC6ATgAvwEryAGGBDcD6gMyBJQEO40ChwI12gEhNyIRJBiBAzMC0AQ8AfQDPwHMBDCWA78BOmAWOBkWOhkUPBcUNxfeAj4A0QJDA-0DOw-_AjPPArsBOgFHPE8UPhcUPBUhRhQtOhAdNSDQAjgP8AE8Dy5BD7cCPC38ATiyAVA3WrwBRwDIAT4BuAFDAhNEFhNDGWhBfRY4GfUCPwAVSAATPBXMAjXjAsEBQQMQRACyAUgBrwFDEAxBFE8_ZBE-FRE8FA83FOICPgCyAkcArwFKtwFKR1tbPz4aMh7CAT4ALEEDKUgAFUYdDEgPDUYPEEQTEEYSWzNg6wI6DdQCPwDXAkMGqAQv3wK9ATsFUj4FtgE7WlwwZeoCNwD9AjwKtQY_DdgCKeoCsgE1BKEBOAF1OnYaOBsjKySFBDcA_QMyA_oDO4EC-QEkhQKOAz8B0wQzBfMCPAjCATrOAQ44EQ43EA04EQ46FBI8Fm8wW8ABMwKoAToaDDwUDzoSEzgaGjobHTwiIzco8gI-APQCOwjcAkME_QIz6AK2AToDqgE_D5kBRA8LQxcaRB8iRic_NUTuAkgAXkQHoAJBAYkCTVpQSFZVSlwlQwQVQRdASBwmNyavAUcAuwE-AaYBQwJsQW0aQxsrODDeAkgAUz8DyAI8AsMCRFFXSFqxATWxAa4BRAOtATe2Ae4COwDcAkMOvQE-FPkDRLUBIEMlG0EgDUMWEkQdHTIhqAFGAKsBQwMRQRMOQxANQRB4M33MAj8H2wI3AecGQwDzAUOBAogCL1mpAT4DGDsdFzwbGj4dGD8gET4XIDAlyQI8AMUGPwCoAUOvAVE_WVUpVbkBNRWIATgAiAErpgG2BDICywQ3AM8CO6sCoAI1JSE3JSE4JRU3Hho1Ih03HiA4JRw3JBEkF8oFMATHBTcCxwU8AsYFPwTEBQ
