# kagi-api 사용 예제

[openapi.json](openapi.json)은 kagi api 문서임.

요청 샘플

```shell
curl https://kagi.com/api/v1/search \
	-H "Authorization: Bearer $KAGI_API_KEY" \
	-H 'Content-Type: application/json' \
	-d '{
		"query": "자바스크립트 책"
	}'
```

<details>
<summary>응답 샘플</summary>

```json
{
	"meta": {
		"trace": "4720acc6bef8dd34553845a438d37bba",
		"ms": 879,
		"node": "asia-east2"
	},
	"data": {
		"related_search": [
			{
				"url": "/search?q=%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8+%EC%B1%85+%EC%B6%94%EC%B2%9C",
				"title": "자바스크립트 책 추천"
			},
			{
				"url": "/search?q=%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8+%EC%B1%85+%EC%B6%94%EC%B2%9C+%EB%94%94%EC%8B%9C",
				"title": "자바스크립트 책 추천 디시"
			},
			{
				"url": "/search?q=%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8+%EC%B1%85+pdf",
				"title": "자바스크립트 책 pdf"
			},
			{
				"url": "/search?q=%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8+%EC%B1%85+%EC%B6%94%EC%B2%9C+2025",
				"title": "자바스크립트 책 추천 2025"
			},
			{
				"url": "/search?q=%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8+%EC%B1%85+%EB%94%94%EC%8B%9C",
				"title": "자바스크립트 책 디시"
			},
			{
				"url": "/search?q=%EB%AA%A8%EB%8D%98+%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8+%EC%B1%85",
				"title": "모던 자바스크립트 책"
			},
			{
				"url": "/search?q=%EB%B0%94%EB%8B%90%EB%9D%BC+%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8.%EC%B1%85",
				"title": "바닐라 자바스크립트.책"
			}
		],
		"search": [
			{
				"url": "https://brunch.co.kr/@skykamja24/789",
				"title": "군 시절부터 읽었던 자바스크립트 책 소개 - 브런치",
				"snippet": "자바스크립트 쿡북. 자바스크립트 코드를 쓰는 여러 아이디어를 얻을 수 있는 책입니다. 현재는 쿡북에서 제안한 방식보다 현대적인 방법이 많아져 100% ...",
				"time": "2025-11-06T00:00:00Z",
				"props": {
					"language": "ko",
					"language_probability": 1.0000683069229126,
					"group_id": "brunch.co.kr"
				}
			},
			{
				"url": "https://product.kyobobook.co.kr/detail/S000001033131",
				"title": "자바스크립트 완벽 가이드 | 데이비드 플래너건 - 교보문고",
				"snippet": "《자바스크립트 완벽 가이드》는 25년 가까이 자바스크립트 프로그래머에게 가장 사랑받은 베스트셀러이며 이번 7판은 자바스크립트 2020 버전에 맞게 완전히 개정됐다.",
				"props": {
					"language": "ko",
					"group_id": "product.kyobobook.co.kr"
				}
			},
			{
				"url": "https://product.kyobobook.co.kr/detail/S000212022852",
				"title": "자바스크립트 | 곽문기 - 교보문고",
				"snippet": "자바스크립트 | 간단한 코딩으로 자바스크립트 실력을 빌드업하자!이 책은 웹 개발을 처음 시작하거나 관심이 있는 모두를 대상으로 쓰여졌습니다. 웹페이지의 효율적인 작성을 위해 웹 표준의 이해와 설명을 시작으로 책…… ... 자바스크립트 | 간단한 코딩으로 자바스크립트 실력을 빌드업하자!이 책은 웹 개발을 처음 시작하거나 관심이 있는 모두를 대상으로 쓰여졌습니다. 웹페이지의 효율적인 작성을 위해 웹 표준의 이해와 설명을 시작으로 책……",
				"props": {
					"language": "ko",
					"group_id": "product.kyobobook.co.kr"
				}
			},
			{
				"url": "https://product.kyobobook.co.kr/detail/S000214921842",
				"title": "Do it! 자바스크립트+제이쿼리 입문 | 정인용 - 교보문고",
				"snippet": "Do it! 자바스크립트+제이쿼리 입문 | 《Do it! 자바스크립트+제이쿼리 입문》 전면 개정 2판 출간! 자바스크립트 기본 문법부터 웹 개발 실무까지 한 권으로 완성한다!누적 5만 5천 명의 독자가 선택한 IT 분야 스테디셀러 《Do i…… ... Do it! 자바스크립트+제이쿼리 입문 | 《Do it! 자바스크립트+제이쿼리 입문》 전면 개정 2판 출간! 자바스크립트 기본 문법부터 웹 개발 실무까지 한 권으로 완성한다!누적 5만 5천 명의 독자가 선택한 IT 분야 스테디셀러 《Do i……",
				"props": {
					"language": "ko",
					"group_id": "product.kyobobook.co.kr"
				}
			},
			{
				"url": "https://product.kyobobook.co.kr/detail/S000001766445",
				"title": "모던 자바스크립트 Deep Dive | 이웅모 - 교보문고",
				"snippet": "《모던 자바스크립트 Deep Dive》에서는 자바스크립트를 둘러싼 기본 개념을 정확하고 구체적으로 설명하고, 자바스크립트 코드의 동작 원리를 집요하게 파헤칩니다. ... 《모던 자바스크립트 Deep Dive》에서는 자바스크립트를 둘러싼 기본 개념을 정확하고 구체적으로 설명하고, 자바스크립트 코드의 동작 원리를 집요하게 파헤칩니다.",
				"image": {
					"url": "https://p.kagi.com/proxy/th?c=fl5H5doFdZVT3TYbM87OdLUpFZozpL-jmDDFIaF0J0qEgK-NXPLihPlRhFqwdx8mAsK9LZ0hQ6jxzB_P7DjUVZk5ZpaEQAC_KF8aLsLwhmzf9NqifnZqGheJPxzsKjNm"
				},
				"props": {
					"language": "ko",
					"group_id": "product.kyobobook.co.kr"
				}
			},
			{
				"url": "https://product.kyobobook.co.kr/detail/S000001810331",
				"title": "혼자 공부하는 자바스크립트 | 윤인성 - 교보문고",
				"snippet": "- 혼자 해도 충분하다! 1:1 과외하듯 배우는 자바스크립트 프로그래밍 자습서 (최신 자바스크립트 표준) 이 책은 독학으로 자바스크립트를 배우는 입문자가 ‘꼭 필요한 내용을 제대로’ 학습할 수 있도록 구성했다.",
				"image": {
					"url": "https://p.kagi.com/proxy/th?c=fl5H5doFdZVT3TYbM87OdJ9v6Sa2IB3QT39X5y015d_uXRda_K8qUhMgWaBEdfLQszj9tUrq-9fZl2v0fqWmnvU-m7bTHi4T-T4LytYxCDYMQ6Ar_oFjxMT-FVD58mCj"
				},
				"props": {
					"language": "ko",
					"group_id": "product.kyobobook.co.kr"
				}
			},
			{
				"url": "https://sw-it.tistory.com/145",
				"title": "프론트엔드 개발자라면 꼭 읽어야 할 JavaScript 추천도서 10권",
				"snippet": "🕒 출간 : 2020년 💡 책 소개 국내 자바스크립트 학습서의 표준으로 불리는 책입니다. 자바스크립트 언어의 동작 원리와 핵심 개념을 깊이 있게 다루어 입문부터 전문가까지 폭넓게 활용할 수 있습니다. 추천 포인트 - 자바스크립트 동작 원리를 정확히 이해 가능 ... 1️⃣ 『모던 자바스크립트 Deep Dive』 출판사 : 위키북스 출간 : 2020년 책 소개 국내 자바스크립트 학습서의 표준으로 불리는 책입니다.",
				"time": "2025-08-22T00:00:00Z",
				"props": {
					"language": "ko",
					"language_probability": 0.9999392628669739,
					"group_id": "sw-it.tistory.com"
				}
			},
			{
				"url": "https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=291483172",
				"title": "자바스크립트 완벽 가이드 | 프로그래밍 인사이트 Programming Insight | 데이비드 플래너건",
				"snippet": "25년 가까이 자바스크립트 프로그래머에게 가장 사랑받은 베스트셀러이며 이번 7판은 자바스크립트 2020 버전에 맞게 완전히 개정됐다. 책 전반에 걸쳐 흥미롭고 유용한 예제를 만날 수 있으며 클래스, 모듈, 이터레...",
				"props": {
					"language": "ko",
					"group_id": "aladin.co.kr"
				}
			},
			{
				"url": "https://ko.javascript.info/",
				"title": "모던 JavaScript 튜토리얼",
				"snippet": "모던 자바스크립트 튜토리얼은 클로저, 문서 객체 모델, 이벤트, 객체 지향 프로그래밍 등의 다양한 주제에 대한 설명과 예시, 과제를 담고 있습니다.",
				"props": {
					"language": "ko",
					"language_probability": 1.0000667572021484,
					"group_id": "ko.javascript.info"
				}
			},
			{
				"url": "https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=282436523",
				"title": "Do it! 자바스크립트 입문 | Do it! 시리즈 | 고경희 | 알라딘",
				"snippet": "웹 개발 입문자부터 실무에서 자바스크립트를 사용할 현업 개발자까지 꼭 알아야 할 자바스크립트 필수 기초 문법을 웹 분야 베스트셀러 저자인 고경희 선생이 모두 모아서 한 권에 담았다.",
				"props": {
					"language": "ko",
					"group_id": "aladin.co.kr"
				}
			},
			{
				"url": "https://search.kyobobook.co.kr/search?keyword=javascript",
				"title": "javascript 검색결과 - 교보문고",
				"snippet": "자바스크립트 기초부터 애플리케이션 배포까지 (프로그래밍인사이트) | PDF도 App에서 필기하며 독서하세요! 이정환 저자(글) · 인사이트. 쿠폰적용가 10% 23,760 ...",
				"props": {
					"language": "ko",
					"language_probability": 0.9994133114814758,
					"group_id": "search.kyobobook.co.kr"
				}
			},
			{
				"url": "https://search.kyobobook.co.kr/search?keyword=%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8",
				"title": "자바스크립트 검색결과 | 교보문고",
				"snippet": "핵심 개념과 동작 원리로 이해하는 자바스크립트 프로그래밍 PDF도 App에서 필기하며 독서하세요! &#39;자바스크립트&#39; 검색결과에 만족하셨나요? 만족해요! 꿈을 키우는 세상 교보문고는 온오프라인을 통틀어 대한민국 최고의 도서쇼핑몰이며 전자책, 음반, 기프트, 문화서비스까지 제공하는 종합문화기업입니다.",
				"props": {
					"language": "ko",
					"group_id": "search.kyobobook.co.kr"
				}
			},
			{
				"url": "https://okky.kr/questions/1385914",
				"title": "자바스크립트 공부하기 좋은책 추천 받고싶습니다 | OKKY Q&amp;A",
				"snippet": "저는 책으로는 모던 자바스크립트 Deep Dive 이웅모 저 추천합니다. 혹은 코어 자바스크립트 정재남 저 도 좋은 책입니다. 이와 별개로 사이트 중에 https ...",
				"time": "2023-01-11T00:00:00Z",
				"props": {
					"language": "ko",
					"language_probability": 1.0000685453414917,
					"group_id": "okky.kr"
				}
			},
			{
				"url": "http://www.easyspub.co.kr/20_Menu/BookView/552/PUB",
				"title": "Do it! 모던 자바스크립트 프로그래밍의 정석 - 이지스퍼블리싱",
				"snippet": "자바스크립트의 모든 것을 한 번에 공부할 수 있는 책이 나왔다! 출간한 후 웹 분야 도서 1위를 꾸준히 지키고 있는 《Do it! HTML+CSS+자바스크립트 ...",
				"time": "2022-11-25T00:00:00Z",
				"props": {
					"language": "ko",
					"language_probability": 1.0000648498535156,
					"group_id": "easyspub.co.kr"
				}
			},
			{
				"url": "https://m.hanbit.co.kr/store/books/book_view.html?p_code=B2955421742",
				"title": "완성된 웹사이트로 배우는 자바스크립트 - 한빛미디어",
				"snippet": "자바스크립트를 통해 다양한 기능을 구현해 볼 수 있게 한 책이다. 책의 목차를 보면 간단한 자바스크립트 기초와, 이벤트, 데이터를 활용하여 다양한 기능들을 구현해 볼 ...",
				"props": {
					"language": "ko",
					"language_probability": 1.0000696182250977,
					"group_id": "m.hanbit.co.kr"
				}
			},
			{
				"url": "https://uzihoon.com/post/bf55dc10-7c04-11ea-b9d8-7dab3c809ac6",
				"title": "자바스크립트 도서 추천 - UZILOG",
				"snippet": "... 자바스크립트 책. 1장의 기본 설명이 끝난 후 2장에서 바로 스코프와 클로저에 대해 다루는 것 자체로 이 책을 설명할 수 있을 것 같다. 자바스크립트 관련 사족은 ...",
				"props": {
					"language": "ko",
					"language_probability": 1.000069499015808,
					"group_id": "uzihoon.com"
				}
			},
			{
				"url": "https://dobbyyo.tistory.com/entry/2026%EB%85%84-%EC%97%85%EB%8D%B0%EC%9D%B4%ED%8A%B8-%EC%B5%9C%EA%B3%A0%EC%9D%98-%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8-%EB%8F%85%ED%95%99-%EC%B6%94%EC%B2%9C-%EA%B0%95%EC%9D%98-TOP-4-%EC%B1%85%EA%B5%90%EC%9E%AC-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C",
				"title": "2026년 업데이트: 최고의 자바스크립트 독학 추천 강의 TOP 4 (+ 책/교재 완벽 가이드)",
				"snippet": "2026년 검증된 BEST 자바스크립트 독학 추천 강의 TOP 4 전 세계 수많은 강의들 중, 2026년 현재 가장 좋은 평가를 받으며 다양한 수준의 학습자를 만족시키는 최고의 자바스크립트 독학 추천 강의 5개를 엄선했습니다.",
				"props": {
					"language": "ko",
					"group_id": "dobbyyo.tistory.com"
				}
			},
			{
				"url": "https://m.blog.naver.com/tlstjdtn321/221875108824",
				"title": "[도서] 자바스크립트 책 추천 : 네이버 블로그",
				"snippet": "이책은 좀 더 세련된 책 입니다. 자바스크립트에 캔버스라는 HTML5에 추가된 기능과 ES6라는 자바스크립트 최신 문법을 공부할 수 있는 책이네요. 스타트업이나 세련된 기술력을 많이 필요로 하는곳에 빨리 투입된다면 추천해드리는 책입니다.",
				"props": {
					"language": "ko",
					"group_id": "blog.naver.com"
				}
			},
			{
				"url": "https://m.blog.naver.com/gomoohouse/222429347038",
				"title": "자바스크립트 코딩기초책 추천 :: 오늘부터 자바스크립트 : 네이버 블로그",
				"snippet": "오늘 소개해드릴 &#39;오늘부터 자바스크립트&#39;라는 책은 프로그래밍을 처음 접하는 초심자들도 자바스크립트에 대해 정말 쉽게 공부할 수 있는 책인 것 같았어요. 자바스크립트 예제 파일이 제공은 물론 요점 정리 부록까지 포함되어있다고 하네요.",
				"props": {
					"language": "ko",
					"group_id": "blog.naver.com"
				}
			},
			{
				"url": "https://party-noodle.tistory.com/69",
				"title": "JavaScript 초보 추천 도서 &lt;제로초의 자바스크립트 입문&gt; / 자바스크립트 입문자가 쉽게 볼 수 있는 책 / 길벗",
				"snippet": "책의 구성 &lt;제로초의 자바스크립트 입문&gt; 은 Part 1에서 기초 공부를 하고 Part 2에서 공부한 기초를 응용하고 Part 3에서 프로그램을 만드는 구성인데요 이런 구성은 배운 지식을 응용해 볼 수 있어 좋았고 개념이 머리에 더 잘 남는 느낌이었습니다",
				"props": {
					"language": "ko",
					"group_id": "party-noodle.tistory.com"
				}
			},
			{
				"url": "https://www.hanbit.co.kr/store/books/look.php?p_code=B8356303939",
				"title": "무던한 개발자를 위한 모던한 자바스크립트 - hanbit.co.kr",
				"snippet": "자바스크립트 ES6 이상에 대응하는 완벽하고도 간결한 최신 자바스크립트 안내서다. 자바, C#, C 언어에서 최신 자바스크립트로 빠르게 전환하고, 이전 버전보다 훨씬 더 강력한 최신 버전을 적용해 생산성을 빠르게 높여보자. 통찰력 있는 개념 설명과 실용적인 예제를 살펴보며 새로운 자바스크립트의 활용법을 배우고, 빠지기 쉬운 함정과 구식 기능을 피하는 법도 알아본다. 최신 자바스크립트의 강력한 개발 도구와 프레임워크를 최대한 활용하는 방법을 터득해 자바스크립트 마스터로 거듭나길 바란다.",
				"props": {
					"language": "ko",
					"group_id": "hanbit.co.kr"
				}
			},
			{
				"url": "https://catchtrend.co.kr/%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8-%EC%B1%85-%EC%B6%94%EC%B2%9C-%EC%88%9C%EC%9C%84-%EB%B2%A0%EC%8A%A4%ED%8A%B8-50-2024%EB%85%84/",
				"title": "자바스크립트 책 추천 순위 베스트 50 (2024년) - 캐치트렌드",
				"snippet": "자바스크립트 책 추천 순위 베스트 50 (2024년)해당 글은 자바스크립트 책 추천 순위 50를 소개하는 글입니다. 해당 사이트에서 판매실적, 사용자 선호도상품 정보 충실도 및 검색 정확도 등을종합적으로 고려한 상품을 추천하고 있습니다.",
				"image": {
					"url": "https://p.kagi.com/proxy/th?c=fl5H5doFdZVT3TYbM87OdIqebbeCWPZfvr2v5-EwdQy1KBTzdUpyk4VTF-0ZIGWWPTxJQY13Y4G51v2fTiJUOU6GUAdSkoQ7i4m-acYpNjmb4M0YxD33q6JV4kA9gC1W"
				},
				"props": {
					"language": "ko",
					"group_id": "catchtrend.co.kr"
				}
			}
		],
		"image": [
			{
				"url": "https://blog.insightbook.co.kr/2022/03/24/%EB%8F%8C%EC%95%84%EC%98%A8-%EC%BD%94%EB%BF%94%EC%86%8C-%EC%B1%85-%E3%80%8A%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C%E3%80%8B-7%ED%8C%90/",
				"title": "돌아온 코뿔소 책, 《자바스크립트 완벽 가이드》 7판 – 도서출판 인사이트",
				"time": "2022-03-24T03:27:00Z",
				"image": {
					"url": "https://blog.insightbook.co.kr/wp-content/uploads/2022/03/kakaotalk_20220323_130255106.jpg?w=1020",
					"width": 1020,
					"height": 1200
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.gY9qM6y25TLVT-M247MShgHaIt?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgEUQjc8mYOw3h0x8T_0ZXfxm2VbGwWxBKTyDXBVQtzwv2lcXXOvLOwYjSz630SX7Hk1AA-NL-qwUN_CCJsyIW5C",
						"height": 557,
						"width": 474
					},
					"language": "ko",
					"language_probability": 1.0000685453414917,
					"group_id": "blog.insightbook.co.kr"
				}
			},
			{
				"url": "http://tech.devmaker.kr/2021/06/01/inside-javascript-part-1",
				"title": "인사이드 자바스크립트 part 1",
				"time": "2024-07-24T22:58:00Z",
				"image": {
					"url": "http://tech.devmaker.kr/assets/images/inside-javascript-part-1/01.jpg",
					"width": 500,
					"height": 648
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.uzvcSWzsX-x0h4ZcA04V0gHaJm?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgHGVqvpNtLrimbuERf_TL41e37I7cAoG620HpqmWXEMH4KUcHtvodhswaGp2e-olAPNxiB8JdceMmXn-dVdmK8Z",
						"height": 614,
						"width": 474
					},
					"group_id": "tech.devmaker.kr"
				}
			},
			{
				"url": "https://thebook.io/080313",
				"title": "더북(TheBook): 코딩 자율학습 HTML + CSS + 자바스크립트",
				"time": "2022-05-19T17:08:00Z",
				"image": {
					"url": "https://thebook.io/img/covers/cover_080313.jpg",
					"width": 934,
					"height": 1200
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.04ireZcUOGAc4yE0cCk6OgHaJg?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgFDe5Jzx7Zj6SwU7K2kFdwDrDm-FNv2dSEUVgNxu17lE10JaPgGa8QiXtZHqJziVxeygRtK2Ud-9bODNH4Tbqfv",
						"height": 608,
						"width": 474
					},
					"group_id": "thebook.io"
				}
			},
			{
				"url": "https://blog.naver.com/yamyamhawa/223318322941",
				"title": "자바스크립트 책 추천 : 인포앤북 자바스크립트 독학 책 : 네이버 블로그",
				"time": "2024-02-23T17:20:00Z",
				"image": {
					"url": "https://blogthumb.pstatic.net/MjAyNDAxMTBfMjQx/MDAxNzA0ODUyNzU2ODM4.MD5Cmy4hl_GTxu_vpAEDfZR-9S3kTrKh-KjAKPajCbYg.Clfjn7yfcUGBhMEigRYe2eAeb7o1Z71EzDZPAELGoDIg.JPEG.100hobby/R0000055.JPG?type=w2",
					"width": 743,
					"height": 743
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.kIqAMNIt0EcVmszPmV9Z0AHaHa?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgFooYLsJA4mt7sTYrj2CCriCPYrdaG99SrdRRW9RMPBJ3BIGSYRIU9I3bi96BaHnAh52fPbZiatSKlMQQiPfnwr",
						"height": 474,
						"width": 474
					},
					"group_id": "blog.naver.com"
				}
			},
			{
				"url": "https://page.kakao.com/content/59366005",
				"title": "자바스크립트+jQuery 마스터 [단행본] - 책 | 카카오페이지",
				"time": "2024-02-26T19:16:00Z",
				"image": {
					"url": "https://page-images.kakaoentcdn.com/download/resource?kid=RK5rN/hzwBitugGb/VXKac6rdACGtIGFOS1rKB1&filename=o1",
					"width": 720,
					"height": 1030
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.LEns24I3xRUa5v3CO1QXHgHaKm?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgGq51AfShr3bMyGAo8oRby8JoOoV5-wwkgdw8-Z-lYHJToQ20rFRYl17ESUtipPtMZBvBy4Jbk0DmDuwayGEEFH",
						"height": 678,
						"width": 474
					},
					"group_id": "page.kakao.com"
				}
			},
			{
				"url": "https://ohseyong.com/%EC%84%9C%ED%8F%89-%EC%B2%98%EC%9D%8C-%EB%A7%8C%EB%82%98%EB%8A%94-%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8/",
				"title": "[서평] 처음 만나는 자바스크립트 – 오세용닷컴",
				"time": "2020-01-30T13:19:00Z",
				"image": {
					"url": "https://ohseyong.com/wp-content/uploads/2020/01/IMG_3184-scaled.jpg",
					"width": 1920,
					"height": 2560
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.qVnef7mAk81CwfJylotgjgHaJ4?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgGj5bn95af6NEqMMV2cO2-QngH_T9SPKoonSJQH19s7ZVTvmxE4xpLYthTXzKCCopgUNP6Ca1LReaHP6n4dbmaS",
						"height": 632,
						"width": 474
					},
					"group_id": "ohseyong.com"
				}
			},
			{
				"url": "https://velog.io/@myugaa_/JSbooks1",
				"title": "개발새발 일기 : #4. 극히 주관적인 자바스크립트 책 겉핥기(1)",
				"time": "2023-03-08T15:01:00Z",
				"image": {
					"url": "https://velog.velcdn.com/images/myugaa_/post/da78d915-a732-4161-9746-239fd0eb0c5a/image.jpg",
					"width": 1000,
					"height": 1334
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.tQMtjJqsSdK7G-PL8BQPcAHaJ4?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgEGjTlSIBms8mzu7S7L9eAcxP-G9QV6tqHiR7uR_9hNVO9di-9TLoyP4Zq_l-V8yWbu4JYv8WeR38uS-w61Pe73",
						"height": 632,
						"width": 474
					},
					"group_id": "velog.io"
				}
			},
			{
				"url": "https://velog.io/@sksms2104/%EC%B1%85%EC%9D%84-%EC%9D%BD%EC%9E%90-%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8-%EC%B1%85",
				"title": "[책을 읽자] 자바스크립트 책",
				"time": "2024-11-04T02:58:00Z",
				"image": {
					"url": "https://velog.velcdn.com/images/sksms2104/post/8903ae78-5e7e-458f-b0da-f7f635496d6c/image.png",
					"width": 598,
					"height": 772
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.3bN8KXEjBWiM1mu7y6FyRwHaJj?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgFgN3jwkJ2JNDkz37iJYX0G4t-1cU5DPcbQ539hl8Z-LLzQVXRp0Pssa72wh5lwjCYTENwzQWDFBrAdSZADKipK",
						"height": 611,
						"width": 474
					},
					"group_id": "velog.io"
				}
			},
			{
				"url": "https://velog.io/@hind_sight/%EB%8F%84%EC%84%9C%EB%A6%AC%EB%B7%B0-%EB%AA%A8%EB%8D%98-%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8-%ED%95%B5%EC%8B%AC-%EA%B0%80%EC%9D%B4%EB%93%9C",
				"title": "[도서리뷰] 모던 자바스크립트 핵심 가이드",
				"time": "2023-02-26T23:24:00Z",
				"image": {
					"url": "https://velog.velcdn.com/images/hind_sight/post/25099826-a19a-418e-b96d-e7528cb68c37/image.png",
					"width": 1080,
					"height": 1440
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.U_S7uUbE_uocxyWLzBp-4gHaJ4?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgFSXrsaqTdB3G6XoTDFQbN7UQmoUJvrgHuISRfEgnwuW6cZHdJWAFf5eRWa16GiKgUAD8iE7An54C6Uv42T59i5",
						"height": 632,
						"width": 474
					},
					"group_id": "velog.io"
				}
			},
			{
				"url": "https://catchtrend.co.kr/%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8-%EC%B1%85-%EC%B6%94%EC%B2%9C-%EC%88%9C%EC%9C%84-%EB%B2%A0%EC%8A%A4%ED%8A%B8-50-2024%EB%85%84/",
				"title": "자바스크립트 책 추천 순위 베스트 50 (2024년) - 캐치트렌드",
				"time": "2024-05-25T12:19:00Z",
				"image": {
					"url": "https://thumbnail10.coupangcdn.com/thumbnails/remote/700x700ex/image/retail/images/2019/10/07/12/4/8860cf65-c221-4b83-8c0e-b9fbc3f92fe1.jpg",
					"width": 700,
					"height": 700
				},
				"props": {
					"thumbnail": {
						"url": "https://p.kagi.com/proxy/OIP.Gj_nFn9PnP22CCVqnZCpHAHaHa?c=LmsDw6wbZDkYnAFWiMowETAocWXRz6lX4Z8ZXJQttgHpFwwUhNT8EN8x3y8vNyb_CFg55mBftYYuxwQbhQS_eHnXu7CWyAVb52FR7Qd4-k8IgUGvU92tB2DTLPRub_OL",
						"height": 474,
						"width": 474
					},
					"group_id": "catchtrend.co.kr"
				}
			}
		]
	}
}
```

</details>
