RACES = {
    "human": {
        "description": "Known as the race of Dae, humans are the most plentiful and dominant of the sentient races. Their settlements sprawl along the fertile valleys and bustling ports. Since the Technology Revolution they have spread even further to the greatest fringes of the world once occupied only by elves and the wild. Their short lifespans have led them to pursue a never-ending quest for progress and to conquer the hostile world around them. While humans are not the best at anything they are decent at just about everything leading to them being the most diverse and widespread race. Humans are defined by where they inhabit rather than racial distinctions and are composed of two main groups. Far Reachers, humans that have ventured from the coastal cities to eke out a better life and the Deltans, those who live among human dominated cities and the delta breadbaskets of the coast regions.",
        "feature_description": "All humans start with 1 extra tag skill (cannot be used to unlock technologies or spells) and are able to grant themselves advantage on a chosen non-combat skill for 1 minute once per day.",
        "other": {
            "skill_tag": 1,
        },
        "ability": {
            "human_advantage": "Gain advantage on a non-combat skill for 1 minute. Available once per day."
        },
        "subraces": {
            "deltan": {
                "skill": {
                    "speechcraft": 5,
                    "mercantile": 5
                },
                "other":{
                    "tech_aptitude": 2,
                    "size": "medium"
                },
                "choices": {
                    "tag": {"great_weapons": {}, "medium_weapons": {}, "finesse_weapons": {}, "reach_weapons": {}, "unarmed": {}, "archery": {}, "throwing_weapons": {}, "explosives": {}, "firearms": {}, "agility": {}, "anatomy": {}, "drama": {}, "endurance": {}, "fibbing": {}, "gambling": {}, "history": {}, "interfacing": {}, "intimidation": {}, "mechanics": {}, "mercantile": {}, "mystic": {}, "nature": {}, "pickpocket": {}, "physicality": {}, "resilience": {}, "science": {}, "speechcraft": {}, "stealth": {}, "theology": {}, "tolerance": {}, "vigilance": {}}
                }
            },
            "far_reacher": {
                "skill": {
                    "endurance": 5,
                    "firearms": 5
                },
                "other": {
                    "magic_aptitude": 2,
                    "size": "medium"
                },
                "choices": {
                    "tag": {"great_weapons": {}, "medium_weapons": {}, "finesse_weapons": {}, "reach_weapons": {}, "unarmed": {}, "archery": {}, "throwing_weapons": {}, "explosives": {}, "firearms": {}, "agility": {}, "anatomy": {}, "drama": {}, "endurance": {}, "fibbing": {}, "gambling": {}, "history": {}, "interfacing": {}, "intimidation": {}, "mechanics": {}, "mercantile": {}, "mystic": {}, "nature": {}, "pickpocket": {}, "physicality": {}, "resilience": {}, "science": {}, "speechcraft": {}, "stealth": {}, "theology": {}, "tolerance": {}, "vigilance": {}}
                }
            }
        }
    },
    "elf": {
        "description": "While many of the races attempt to bend the world to their whims, the Elven race has always practiced a sacred partnership with this realm. Elves draw from the well of Arcanum to ignite their spirits making them powerful spell casters and stark opponents to technology which they view muddles the arcane balance the world relies on. Therefore, many elves live far from human and dwarvish settlements, but as human cities have expanded, the elvish people have moved further and further to the fringes of the world. There are elves which have chosen modernity, however, and choose to live amongst humans. There are 2 primary elven groups; The Sun elves (Anor) hail from the dense forests of the world and are short in stature with warm orange or yellow skin. The Moon elves (Ithel) have no true home of their own but rather find meaning amongst the waking world, they are slender and extremely tall with white hair and pale skin. Elves can be born with certain animal characteristics such as hooved legs, antlers, scales, cat eyes, and much more.",
        "feature_description": "All elves start with a +5 Magickal Aptitude and the ability to communicate with plants and animals for 10 minutes once per day.",
        "other": {
            "magic_aptitude": 5,
        },
            "ability": {
                "commune_with_nature": "Communicate with plants and animals for 10 minutes. Available once per day."
        },
        "subraces": {
            "sun_elf": {
                "skill": {
                    "vigilance": 5
                },
                "ability": {
                    "healing_light": "Create a small orb of light emanating 30 feet for one turn. All creatures within the 30 foot radius are healed 2d8.",
                },
                "choices": {
                    "size": {
                        "small": {},
                        "medium": {}
                    }
                }
            },
            "moon_elf": {
                "attribute": {
                    "willpower": 1
                },
                "stat": {
                    "mana": 25
                },
                "other": {
                    "size": "large"
                }
            }
        }
    },

    "Dwarf": {
        "description": "Hailing from deep underground, the Dwarves are a hardy and proud race with roots stretching almost as deep as the elves. For eons almost all the great metals, gems, and crafts of the world originated from their mines and the many dwarf sects of old prospered. Some today still stick to these roots delving deeper and deeper beneath the surface, but many more have ventured above opening grand ventures with the numerous human societies. Many of the great advancements in tech are thanks to the aid of this new generation of dwarves looking to carve out a new path for their kind. All the while, the dwarves of the deep have slowly faded into obscurity, becoming almost legend to all but the most learned. Beyond the Dwarves of flesh, however, live the Atlas, a race of dwarves made of stone and crystal. They are born from great underground lava pools and their age directly translates into physical erosion. Little is known of this mystic race beyond their reverence to the most eldritch of gods and their unmatched ability to hew the deep. ",
        "feature_description": "All dwarves can adjust their eyesight granting them innate darkvision for 120 ft and are immune to the frightened condition.",
        "ability": {
            "dwarven_eyes": "120 ft of darkvision.",
            "dwarven_courage": "Immune to frightened condition."
        },
        "subraces": {
            "surface_dwarf": {
                "skill": {
                    "interfacing": 5,
                    "mechanics": 5
                },
                "other": {
                    "tech_aptitude": 5,
                    "size": "small"
                }
            },
            "deep_dwarf": {
                "skill": {
                    "theology": 5,
                    "mystic": 5
                },
                "other": {
                    "ward": 4,
                    "size": "small"
                }
            },
            "atlas_dwarf": {
                "stat": {
                    "ac": 2
                },
                "ability": {
                    "stoneform": "Cast petrify on yourself for 1 minute. Available once per day.",
                },
                "other": {
                    "size": "small"
                }
            }
        }
    },

    "orckin": {
        "description": "Orckin originate from the Oresha, an adjacent dimensional plain to our own. The term Orckin is a group term encompassing Orcs, Ogres, and Goblins. All of these races share Orckin spirit, an innate strength which bolsters their vitality and resolve. Orckin are renowned for their kinship, and it is said that once an Orckin family accepts you into their fold the bond can never be broken. In recent decades the Orckin have fallen between the cracks of human society and struggle to stay afloat amongst this new urban age. Orcs are the most common of the Orckin, they are similar in size to humans but have a more muscular build. Ogres are the largest of the sentient races with huge muscular hunched backs and tough skin. Goblins are the smallest of the sentient races with narrow faces and long floppy ears.",
        "feature_description": "All orckin can reduce the AP cost of all actions by 1 until the start of their next turn once per day and gain 1 extra health point per level.",
        "ability": {
            "action_surge": "All actions cost one less AP until the start of your next turn. Available once per day.",
            "stout": "Gain 1 max HP per level"
        },
        "subraces": {
            "orcs": {
                "skill": {
                    "physicality": 10,
                    "intimidation": 5
                },
                "other": {
                    "size": "medium"
                }
            },
            "ogre": {
                "attribute": {
                    "might": 1
                },
                "ability": {
                    "tough_skin": "Choose a physical damage type. Become resistant to that damage type for 1 minute. Available once per day.",
                },
                "other": {
                    "size": "large"
                }
            },
            "goblin": {
                "skill": {
                    "explosives": 10,
                    "tolerance": 5
                },
                "other": {
                    "size": "small"
                }
            }
        }
    },

    "stig": {
        "description": "Swarming beneath the surface in immense hives dwell the Stig, an insectoid race that works harmoniously to serve their monarch (Rok’ta) and expand their colony. Stig live within a rigid social caste, their very anatomy being shaped by the job they are chosen to fulfill. In Stig society those who fall short of their duties, pursue independent thought, or otherwise disrupt the hive are often rejected. When a Stig is rejected, they are cast out from their hive, never to return. These rejects make up the majority of Stig dwelling among the surface races, now searching for new purposes.",
        "feature_description": "All Stig can telepathically communicate for 1 minute up to 30 ft once per day and gain the Pickled Stomach perk. At level 3 you can pick one evolution and at level 7 and level 11 the evolution is enhanced.",
        "ability": {
            "hive_mind": "Speak telepathically within 30ft for 1 minute. Available once per day.",
            "evolve": "At level 3, choose a subrace evolution."
        },
        "other": {
            "perk": "pickled_stomach",
        },
        "subraces": {
            "wings": {
                "ability": {
                    "level 3": "Negate fall damage by half.",
                    "level 7": "Use movement to fly. Must finish movement grounded or fall.",
                    "level 11": "Stay in flight indefinitely."
                },
                "other": {
                    "size": "medium"
                }
            },
            "honeypot": {
                "ability": {
                    "level 3": "Create 3 doses of nectar. Consuming nectar grants the full condition and heals 1d6+1 HP.",
                    "level 7": "Create 5 doses of nectar. Consuming nectar grants the full condition and heals 2d6+2 HP.",
                    "level 11": "Create 8 doses of nectar. Consuming nectar grants the full condition and heals 3d6+3 HP."
                },
                "other": {
                    "size": "medium"
                }
            },
            "claws": {
                "ability": {
                    "level 3": "Attack dealing 1d4+Might/Dexterity modifier. The attack automatically succedes and costs no AP. Available once per day.",
                    "level 7": "Attack dealing 1d8+Might/Dexterity modifier. The attack automatically succedes and costs no AP. Available twice per day.",
                    "level 11": "Attack dealing 1d12+Might/Dexterity modifier. The attack automatically succedes and costs no AP. Available once three times per day."
                },
                "other": {
                    "size": "medium"
                }
            }
        }
    },

    "Vessel": {
        "description": "The Vessels are steeped in mystery and superstition with their true origins obscured. All that is known of their beginnings is that they were created long ago by a powerful mortal who sought to craft new sentient life. They are not organic, but rather souls enshrined or entrapped within a constructed shell. They often take the appearance of a human sized doll with marble eyes and wooden limbs sewn with thread. Their ability to survive without the need for air, food, water, and sleep has allowed some to persevere through the ages. For 2,000 years the vessels have pursued purpose amongst the other races, but distrust often led to their banishment or demise. Today the vessels are a dwindling species slowly fading into the annals of history. ",
        "feature_description": "Vessels can instantly revive themselves and restore their full HP at the start of their next turn, but increase their damage tier by 1. They have an innate 4 AC, are immune to poison, they do not need to eat, drink, sleep, or breathe, and do not take wounds when dropped to 0 HP. They cannot benefit from drugs or consumables and can only regain health using repair kits. When downed Vessels gain a tier of damage. ",
        "subraces": {
            "vessel": {
                "stat": {
                    "ac": 4
                },
                "ability": {
                    "beyond_flesh": "Immune to poison. Do not need to eat, sleep, or breath",
                    "backup_systems": "When reduced to 0 HP, revive to max HP at the start of your next turn. Do not take a wound. Increase damage tier."
                },
                "other": {
                    "size": "medium"
                }
            }
        }
    }
}