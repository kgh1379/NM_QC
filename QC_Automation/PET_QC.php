<html xmlns="http://www.w3.org/1999/xhtml" lang="eng" xml:lang="eng"><input type="hidden" id="__yoroi_connector_api_injected_type" value="prod"><!--<![endif]--><head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>Dose Calibarotor</title>
<meta http-equiv="X-UA-Compatible" content="IE=Edge,Chrome=1">
<link type="text/css" rel="stylesheet" href="/css/common_v2.css">
<link type="text/css" rel="stylesheet" href="/css/does.css">
<!--[if lt IE 8]>
	<script src="http://ie7-js.googlecode.com/svn/version/2.1(beta4)/IE8.js">IE7_PNG_SUFFIX=".png";</script>
<![endif]-->
<script type="text/javascript" src="/script/jquery.min.3.3.1.js"></script>
<script type="text/javascript" src="/script/common.js"></script>
<script type="text/javascript" src="/script/user.js"></script>
<script type="text/javascript" src="/script/regist.js"></script>

<script language="javascript" src="/script/jquery-ui.min.js"></script>
<script language="javascript" src="/script/jquery.ui.datepicker-ko.js"></script>
<link rel="stylesheet" type="text/css" href="/css/jquery-flick.css">
<style type="text/css">
	.ui-datepicker{width:17em;}
	.ui-datepicker table{width:100%;}
	.ui-datepicker th { padding: .2em .0em;}
	.ui-datepicker td span, .ui-datepicker td a { padding: .0em; text-align:center;}
	.ui-datepicker select.ui-datepicker-month, { width: 20%;}
	.ui-datepicker select.ui-datepicker-year { width: 40%;}
	img.ui-datepicker-trigger { margin:3px 0 5px 4px !important; vertical-align:bottom;}
</style>
<script src="chrome-extension://idnnbdplmphpflfnlkomgpfbpcgelopg/inpage.js" id="xverse-wallet-provider" data-is-priority="true"></script></head>

<body>

<div class="wrapper">
	<div id="header">
    	<div>
	        <dl id="skipNavi">
	            <dt>Skip Navigation</dt>
	            <dd><a href="#container">Skip to contents</a></dd>
	        </dl>
	
	        <h1><a href="/" title="홈으로 이동"><img src="/image/header_logo.png" alt="Dose Calibarotor 정도관리"></a></h1>    
            
            <ul id="gnb">
			                				<li><a href="/regist/postform.php">점검 결과 입력</a></li>
                				<li><a href="/regist/list.php">점검 리스트</a></li>
                				<li><a href="/equipment/">장비 관리</a></li>
                				<li><a href="/reference/">Reference Source 관리</a></li>
                				<li><a href="/operator/">담당자 관리</a></li>
                				<li><a href="/report/">Report</a></li>
                			            </ul>

            
            <div class="util">
				<p>접속병원 : 서울특별시 보라매병원</p>
            	<dl>
            		<dt>김재일님 최근방문일 :</dt>
            		<dd>2025-02-28 09:28:58</dd>
            	</dl>
                <ul>
                	<li><a href="/member/modifyform.php" title="회원정보 보기">회원정보</a></li>
                	<li><a href="/member/logout.php" title="로그아웃">로그아웃</a></li>
                	                </ul>
            </div> <!-- //util -->
    	</div>
    </div> <!-- //header -->
   
    <div id="container">
    	<div class="contents">

			<div class="titArea">
				<h2>점검 결과 입력</h2>
				<dl>
					<dt class="hidden">현재 페이지 경로</dt>
					<dd>Home &gt; 점검 결과 입력</dd>
				</dl>
			</div>
			

			<div class="subCon">

				<ul class="institutionInfo">
					<li><span>Institution : </span>서울특별시 보라매병원</li>
					<li><span>Number : </span>031</li>
				</ul>

				<div class="formArea">
					<form method="post" action="regist_proc.php" name="regist_frm" id="regist_frm">
					<input type="hidden" name="gubun" id="gubun" value="regist">
					<input type="hidden" name="page" id="page" value="">
					<input type="hidden" name="regist_num" id="regist_num" value="">
					<input type="hidden" name="hos_name" id="hos_name" value="서울특별시 보라매병원">
					<input type="hidden" name="hos_code" id="hos_code" value="031">
					<input type="hidden" name="reg_id" id="reg_id" value="d031_adm">
					<input type="hidden" name="check_status" id="check_status" value="I">
						<fieldset>
							<legend>입력</legend>

							<h3 class="subTit tm0">Dose calibrator Info.</h3>
							<table class="inputTbl">
								<colgroup>
									<col style="width: 15%;">
									<col style="width: 35%;">
									<col style="width: 15%;">
									<col style="width: 35%;">
								</colgroup>
								<tbody>
									<tr>
										<th>Category</th>
										<td colspan="3" class="multi">
											<label for="category1"><input type="radio" name="category" id="category1" value="1" checked="">Constancy (매일)</label>
																						<div>
												<select name="yearv" id="yearv">
																										<option value="2019">2019</option>
																										<option value="2020">2020</option>
																										<option value="2021">2021</option>
																										<option value="2022">2022</option>
																										<option value="2023">2023</option>
																										<option value="2024">2024</option>
																										<option value="2025" selected="">2025</option>
																										<option value="2026">2026</option>
																									</select>
												<span>년</span>
												<select name="monthv" id="monthv">
																																							<option value="01">01</option>
																																							<option value="02" selected="">02</option>
																																							<option value="03">03</option>
																																							<option value="04">04</option>
																																							<option value="05">05</option>
																																							<option value="06">06</option>
																																							<option value="07">07</option>
																																							<option value="08">08</option>
																																							<option value="09">09</option>
																																							<option value="10">10</option>
																																							<option value="11">11</option>
																																							<option value="12">12</option>
																									</select>
												<span>월</span>
											</div>
																						<label for="category2"><input type="radio" name="category" id="category2" value="2">Linearity (분기)</label>
																						<label for="category3"><input type="radio" name="category" id="category3" value="3">Accuracy (연간)</label>
																					</td>
									</tr>
																		<tr>
										<th><label for="model_sid">Model</label></th>
										<td>
											<select name="model_sid" id="model_sid" class="MODEL_CHK">
												<option value=""> - Select -</option>
																								<option value="107" selected="">CRC-25 PET (270216)</option>
																								<option value="99">CRC-25 R (250862)</option>
																								<option value="105">CRC-55t (531371H)</option>
																								<option value="106">CRC-Ultra (410053)</option>
																							</select>
											<input type="hidden" name="model_chk" id="model_chk" value="107">
										</td>
										<th>제조사</th>
										<td><span id="company">Capintec</span></td>
									</tr>
									<tr>
										<th>Serial No</th>
										<td><span id="serial_no">270216</span></td>
										<th>설치장소</th>
										<td><span id="install_loc">PET-CT 주사실</span></td>
									</tr>
									<tr>
										<th>설치일자</th>
										<td><span id="install_date">2023-11-06</span></td>
										<th>담당자</th>
										<td><span id="operator"></span></td>
									</tr>
									<tr>
										<th>관리자 1</th>
										<td><span id="administrator1"></span></td>
										<th>관리자 2</th>
										<td><span id="administrator2"></span></td>
									</tr>
								</tbody>
							</table>
																					<h3 class="subTit">Reference Source Info.</h3>
							<table class="inputTbl">
								<colgroup>
									<col style="width: 15%;">
									<col style="width: 35%;">
									<col style="width: 15%;">
									<col style="width: 35%;">
								</colgroup>
								<tbody>
									<tr>
										<th><label for="">핵종</label></th>
										<td>
											<select name="ref1_nuclide_sid" id="ref1_nuclide_sid" class="REFERENCE_CHK">
												<option value=""> - Select -</option>
																								<option value="77">Ba-133 (2009-07-01)</option>
																								<option value="76">Cs-137 (2009-07-01)</option>
																							</select>
										</td>
										<th>제조사</th>
										<td><span id="ref1_company">Capintec</span></td>
									</tr>
									<tr>
										<th>Activity</th>
										<td><span id="ref1_activity_view">199.7</span>
												<input type="hidden" name="ref1_activity" id="ref1_activity" value="199.7">
												<span id="ref1_activity_unit">μCi</span>
												<input type="hidden" name="ref1_activity_unit_num" id="ref1_activity_unit_num" value="uci">
										</td>
										<th>Calibration date</th>
										<td><span id="ref1_calib_date_view">2009-07-01 00:00</span>
												<input type="hidden" name="ref1_calib_date" id="ref1_calib_date" value="2009-07-01">
												<input type="hidden" name="ref1_calib_time" id="ref1_calib_time" value="00:00">
										</td>
									</tr>
								</tbody>
							</table>
							<h3 class="subTit">Result Data.</h3>
							<table class="inputTbl">
								<colgroup>
									<col style="width: 15%;">
									<col style="width: 35%;">
									<col style="width: 15%;">
									<col style="width: 35%;">
								</colgroup>
								<tbody>
									<tr>
										<th><label for="res_checkdate">측정일자</label></th>
										<td class="multi">
											<input type="text" name="res_checkdate" id="res_checkdate" class="date hasDatepicker" value="" readonly="" style="width: 120px;"><img class="ui-datepicker-trigger" src="/image/icon_calendar.png" alt="..." title="..." style="margin-left: 10px;">
										</td>

										<th><label for="">측정시간</label></th>
										<td class="multi">
																						<select name="hourv" id="hourv">
																																			<option value="00">00</option>
																																			<option value="01">01</option>
																																			<option value="02">02</option>
																																			<option value="03">03</option>
																																			<option value="04">04</option>
																																			<option value="05">05</option>
																																			<option value="06">06</option>
																																			<option value="07">07</option>
																																			<option value="08">08</option>
																																			<option value="09">09</option>
																																			<option value="10">10</option>
																																			<option value="11">11</option>
																																			<option value="12">12</option>
																																			<option value="13">13</option>
																																			<option value="14">14</option>
																																			<option value="15">15</option>
																																			<option value="16">16</option>
																																			<option value="17">17</option>
																																			<option value="18">18</option>
																																			<option value="19">19</option>
																																			<option value="20">20</option>
																																			<option value="21">21</option>
																																			<option value="22">22</option>
																																			<option value="23">23</option>
																						</select>
											<span>:</span>
											<select name="minutev" id="minutev">
																																			<option value="00">00</option>
																																			<option value="01">01</option>
																																			<option value="02">02</option>
																																			<option value="03">03</option>
																																			<option value="04">04</option>
																																			<option value="05">05</option>
																																			<option value="06">06</option>
																																			<option value="07">07</option>
																																			<option value="08">08</option>
																																			<option value="09">09</option>
																																			<option value="10">10</option>
																																			<option value="11">11</option>
																																			<option value="12">12</option>
																																			<option value="13">13</option>
																																			<option value="14">14</option>
																																			<option value="15">15</option>
																																			<option value="16">16</option>
																																			<option value="17">17</option>
																																			<option value="18">18</option>
																																			<option value="19">19</option>
																																			<option value="20">20</option>
																																			<option value="21">21</option>
																																			<option value="22">22</option>
																																			<option value="23">23</option>
																																			<option value="24">24</option>
																																			<option value="25">25</option>
																																			<option value="26">26</option>
																																			<option value="27">27</option>
																																			<option value="28">28</option>
																																			<option value="29">29</option>
																																			<option value="30">30</option>
																																			<option value="31">31</option>
																																			<option value="32">32</option>
																																			<option value="33">33</option>
																																			<option value="34">34</option>
																																			<option value="35">35</option>
																																			<option value="36">36</option>
																																			<option value="37">37</option>
																																			<option value="38">38</option>
																																			<option value="39">39</option>
																																			<option value="40">40</option>
																																			<option value="41">41</option>
																																			<option value="42">42</option>
																																			<option value="43">43</option>
																																			<option value="44">44</option>
																																			<option value="45">45</option>
																																			<option value="46">46</option>
																																			<option value="47">47</option>
																																			<option value="48">48</option>
																																			<option value="49">49</option>
																																			<option value="50">50</option>
																																			<option value="51">51</option>
																																			<option value="52">52</option>
																																			<option value="53">53</option>
																																			<option value="54">54</option>
																																			<option value="55">55</option>
																																			<option value="56">56</option>
																																			<option value="57">57</option>
																																			<option value="58">58</option>
																																			<option value="59">59</option>
																						</select>
										</td>
									</tr>
									<tr>
										<th>육안검사</th>
										<td class="multi">
											<label for="res_micrography1"><input type="radio" name="res_micrography" id="res_micrography1" class="" alt="" kind="" value="1"> Yes</label><label for="res_micrography2"><input type="radio" name="res_micrography" id="res_micrography2" class="" alt="" kind="" value="0"> No</label>										</td>
										<th><label for="">배후방사능(BKG)</label></th>
										<td class="multi">
											<input type="text" name="res_bkg" id="res_bkg" value="" class="onlynumber" style="width: 100px;">
											<span id="res_bkg_unit">μCi</span>
										</td>
									</tr>
									<tr>
										<th>핵종 1</th>
										<td colspan="3" class="multi">
											<select name="res_nuclide1_sid" id="res_nuclide1_sid" style="width: 150px;" class="CALCULATED">
												<option value=""> - Select -</option>
																								<option value="12">Ba-133</option>
																								<option value="11">Cs-137</option>
																							</select>

											<label for="res_measured_act1" class="lm30">Measured Act. :</label>
											<input type="text" name="res_measured_act1" id="res_measured_act1" value="" class="onlynumber" style="width: 150px;">
											<span id="res_measured_act1_unit">μCi</span>

											<span for="" class="lm30">Calculated act. : 
											<span id="res_calculated_act1_view"></span>
											<input type="hidden" name="res_calculated_act1" id="res_calculated_act1" value="">
											<span id="res_calculated_act1_unit">μCi</span>
											</span>
										</td>
									</tr>
									<tr>
										<th>핵종 2</th>
										<td colspan="3" class="multi">
											<select name="res_nuclide2_sid" id="res_nuclide2_sid" style="width: 150px;" class="CALCULATED">
												<option value=""> - Select -</option>
																								<option value="1">Tc-99m</option>
																								<option value="2">I-131</option>
																								<option value="3">I-123</option>
																								<option value="4">Tl-201</option>
																								<option value="5">Ga-67</option>
																								<option value="6">In-111</option>
																								<option value="7">F-18</option>
																								<option value="8">C-11</option>
																								<option value="9">N-13</option>
																								<option value="10">O-15</option>
																								<option value="11">Cs-137</option>
																								<option value="12">Ba-133</option>
																								<option value="13">Co-57</option>
																							</select>

											<label for="res_measured_act2" class="lm30">Measured Act. :</label>
											<input type="text" name="res_measured_act2" id="res_measured_act2" value="" class="onlynumber" style="width: 150px;">
											<span id="res_measured_act2_unit">μCi</span>

											<span for="" class="lm30">Calculated act. : 
											<span id="res_calculated_act2_view"></span>
											<input type="hidden" name="res_calculated_act2" id="res_calculated_act2" value="">
											<span id="res_calculated_act2_unit">μCi</span>
											</span>
										</td>
									</tr>
									<tr>
										<th>핵종 3</th>
										<td colspan="3" class="multi">
											<select name="res_nuclide3_sid" id="res_nuclide3_sid" style="width: 150px;" class="CALCULATED">
												<option value=""> - Select - </option>
																								<option value="1">Tc-99m</option>
																								<option value="2">I-131</option>
																								<option value="3">I-123</option>
																								<option value="4">Tl-201</option>
																								<option value="5">Ga-67</option>
																								<option value="6">In-111</option>
																								<option value="7">F-18</option>
																								<option value="8">C-11</option>
																								<option value="9">N-13</option>
																								<option value="10">O-15</option>
																								<option value="11">Cs-137</option>
																								<option value="12">Ba-133</option>
																								<option value="13">Co-57</option>
																							</select>

											<label for="res_measured_act3" class="lm30">Measured Act. :</label>
											<input type="text" name="res_measured_act3" id="res_measured_act3" value="" class="onlynumber" style="width: 150px;">
											<span id="res_measured_act3_unit">μCi</span>

											<span for="" class="lm30">Calculated act. : 
											<span id="res_calculated_act3_view"></span>
											<input type="hidden" name="res_calculated_act3" id="res_calculated_act3" value="">
											<span id="res_calculated_act3_unit">μCi</span>
											</span>
										</td>
									</tr>
									<tr>
										<th>% off</th>
										<td class="multi">
											<select name="res_deviation_sel" id="res_deviation_sel" class="DEVIATION" style=""><option value=""> - Select -</option><option value="1">핵종 1</option><option value="2">핵종 2</option><option value="3">핵종 3</option></select>											<span for="" class="lm30">deviation : 
											<span id="res_deviation_view"></span> %
											<input type="hidden" name="res_deviation" id="res_deviation" value="">
											</span>
										</td>
										<th><label for="">시행자</label></th>
										<td>
											<select name="res_operator_sid" id="res_operator_sid">
												<option value=""> - Select -</option>
																							</select>
										</td>
									</tr>
								</tbody>
							</table>

							<ul class="note">
															<li>※ 허용 범위: ± 0 ~ 5 % : 계속 사용 가능, ± 5 ~ 10 % : 보정 값 적용 후 사용 가능, ± 10 % 이상 : 사용 중지 후 수리 및 교정 후 사용 가능</li>
															<li class="fcRed">※ 최초 저장 후 30일<!-- 48시간 -->이 지나거나 입력 완료시 수정 불가</li>
							</ul>
															<div class="btn btnArea">
									<input type="submit" value="저장" class="btnDef">
																	</div>
																				</fieldset>
					</form>
				</div>
								<div class="tm30 bm30">
								<table class="listTbl">
					<colgroup>
						<col style="width: 5%;">
						<col style="width: 8%;">
						<col style="width: 7%;">
						<col style="width: 12%;">
						<col style="width: 4%;">
						<col style="width: 9%;">
												<col style="width: 12%;">
						<col style="width: 12%;">
						<col style="width: 12%;">
												<col style="width: 6%;">
						<col style="width: 8%;">
						<col style="width: 5%;">
					</colgroup>
					<thead>
						<tr>
							<th rowspan="2">No.</th>
							<th rowspan="2">Model /<br>Serial no.</th>
							<th rowspan="2">핵 종</th>
							<th colspan="6">Result</th>
							<th rowspan="2">상태</th>
							<th rowspan="2">저장일시</th>
							<th rowspan="2">관리</th>
						</tr>
						<tr>
							<th>측정일시</th>
							<th>단위</th>
													<th>BKG</th>
							<th>핵종1 / M / C</th>
							<th>핵종2 / M / C</th>
							<th>핵종3 / M / C</th>
												</tr>
					</thead>
											<tbody><tr>
							<td colspan="11" style="height:50px;"> 등록된 결과가 없습니다. </td>
						</tr>
											</tbody>
				</table>
				</div>
							</div>
			<!-- //subCon -->

  		</div> <!-- //contents -->
    </div> <!-- //container -->
	
	
	
</div> <!-- //wrapper -->



<div id="ui-datepicker-div" class="ui-datepicker ui-widget ui-widget-content ui-helper-clearfix ui-corner-all" style="position: absolute; top: 750.167px; left: 862.229px; z-index: 1; display: none;"><div class="ui-datepicker-header ui-widget-header ui-helper-clearfix ui-corner-all"><a class="ui-datepicker-prev ui-corner-all" data-handler="prev" data-event="click" title="이전달"><span class="ui-icon ui-icon-circle-triangle-w">이전달</span></a><a class="ui-datepicker-next ui-corner-all" data-handler="next" data-event="click" title="다음달"><span class="ui-icon ui-icon-circle-triangle-e">다음달</span></a><div class="ui-datepicker-title"><select class="ui-datepicker-year" data-handler="selectYear" data-event="change"><option value="1926">1926</option><option value="1927">1927</option><option value="1928">1928</option><option value="1929">1929</option><option value="1930">1930</option><option value="1931">1931</option><option value="1932">1932</option><option value="1933">1933</option><option value="1934">1934</option><option value="1935">1935</option><option value="1936">1936</option><option value="1937">1937</option><option value="1938">1938</option><option value="1939">1939</option><option value="1940">1940</option><option value="1941">1941</option><option value="1942">1942</option><option value="1943">1943</option><option value="1944">1944</option><option value="1945">1945</option><option value="1946">1946</option><option value="1947">1947</option><option value="1948">1948</option><option value="1949">1949</option><option value="1950">1950</option><option value="1951">1951</option><option value="1952">1952</option><option value="1953">1953</option><option value="1954">1954</option><option value="1955">1955</option><option value="1956">1956</option><option value="1957">1957</option><option value="1958">1958</option><option value="1959">1959</option><option value="1960">1960</option><option value="1961">1961</option><option value="1962">1962</option><option value="1963">1963</option><option value="1964">1964</option><option value="1965">1965</option><option value="1966">1966</option><option value="1967">1967</option><option value="1968">1968</option><option value="1969">1969</option><option value="1970">1970</option><option value="1971">1971</option><option value="1972">1972</option><option value="1973">1973</option><option value="1974">1974</option><option value="1975">1975</option><option value="1976">1976</option><option value="1977">1977</option><option value="1978">1978</option><option value="1979">1979</option><option value="1980">1980</option><option value="1981">1981</option><option value="1982">1982</option><option value="1983">1983</option><option value="1984">1984</option><option value="1985">1985</option><option value="1986">1986</option><option value="1987">1987</option><option value="1988">1988</option><option value="1989">1989</option><option value="1990">1990</option><option value="1991">1991</option><option value="1992">1992</option><option value="1993">1993</option><option value="1994">1994</option><option value="1995">1995</option><option value="1996">1996</option><option value="1997">1997</option><option value="1998">1998</option><option value="1999">1999</option><option value="2000">2000</option><option value="2001">2001</option><option value="2002">2002</option><option value="2003">2003</option><option value="2004">2004</option><option value="2005">2005</option><option value="2006">2006</option><option value="2007">2007</option><option value="2008">2008</option><option value="2009">2009</option><option value="2010">2010</option><option value="2011">2011</option><option value="2012">2012</option><option value="2013">2013</option><option value="2014">2014</option><option value="2015">2015</option><option value="2016">2016</option><option value="2017">2017</option><option value="2018">2018</option><option value="2019">2019</option><option value="2020">2020</option><option value="2021">2021</option><option value="2022">2022</option><option value="2023">2023</option><option value="2024">2024</option><option value="2025" selected="selected">2025</option><option value="2026">2026</option><option value="2027">2027</option></select>년<select class="ui-datepicker-month" data-handler="selectMonth" data-event="change"><option value="0">1월</option><option value="1" selected="selected">2월</option><option value="2">3월</option><option value="3">4월</option><option value="4">5월</option><option value="5">6월</option><option value="6">7월</option><option value="7">8월</option><option value="8">9월</option><option value="9">10월</option><option value="10">11월</option><option value="11">12월</option></select></div></div><table class="ui-datepicker-calendar"><thead><tr><th scope="col" class="ui-datepicker-week-end"><span title="일">일</span></th><th scope="col"><span title="월">월</span></th><th scope="col"><span title="화">화</span></th><th scope="col"><span title="수">수</span></th><th scope="col"><span title="목">목</span></th><th scope="col"><span title="금">금</span></th><th scope="col" class="ui-datepicker-week-end"><span title="토">토</span></th></tr></thead><tbody><tr><td class=" ui-datepicker-week-end ui-datepicker-other-month ui-datepicker-unselectable ui-state-disabled">&nbsp;</td><td class=" ui-datepicker-other-month ui-datepicker-unselectable ui-state-disabled">&nbsp;</td><td class=" ui-datepicker-other-month ui-datepicker-unselectable ui-state-disabled">&nbsp;</td><td class=" ui-datepicker-other-month ui-datepicker-unselectable ui-state-disabled">&nbsp;</td><td class=" ui-datepicker-other-month ui-datepicker-unselectable ui-state-disabled">&nbsp;</td><td class=" ui-datepicker-other-month ui-datepicker-unselectable ui-state-disabled">&nbsp;</td><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">1</a></td></tr><tr><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">2</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">3</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">4</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">5</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">6</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">7</a></td><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">8</a></td></tr><tr><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">9</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">10</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">11</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">12</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">13</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">14</a></td><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">15</a></td></tr><tr><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">16</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">17</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">18</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">19</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">20</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">21</a></td><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">22</a></td></tr><tr><td class=" ui-datepicker-week-end " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">23</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">24</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">25</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">26</a></td><td class=" " data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default" href="#">27</a></td><td class=" ui-datepicker-days-cell-over  ui-datepicker-today" data-handler="selectDay" data-event="click" data-month="1" data-year="2025"><a class="ui-state-default ui-state-highlight" href="#">28</a></td><td class=" ui-datepicker-week-end ui-datepicker-other-month ui-datepicker-unselectable ui-state-disabled">&nbsp;</td></tr></tbody></table></div><deepl-input-controller></deepl-input-controller></body></html>